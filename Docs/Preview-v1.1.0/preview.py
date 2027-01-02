"""Build or verify the portable preview from the checked-in CSVs and existing guide icons."""
import argparse
import csv
import hashlib
import io
import json
import re
import runpy
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ARCHIVE = HERE / "Heartfelt-Gold-v1.1.0-Preview.zip"


def read(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


def check(value, label):
    if not value:
        raise ValueError(label)


def habitats(pokedex):
    engine = ROOT / "HG-Engine"
    build = engine / "preview-v1.1.0"
    generator = runpy.run_path(str(build / "scripts/generate_pokedex_area.py"))
    canonical, maximum = generator["parse_species"](
        build / "include/constants/species.h", engine / "data/FormToSpeciesMapping.c")
    lists = generator["build_encounter_lists"](
        build / "data/Encounters.c", engine / "include/constants/encounter_tables.h",
        canonical, maximum)
    tree_lists = [[set() for _ in range(8)] for _ in lists]
    generator["add_headbutt_lists"](tree_lists, build / "data/Headbutt.c", canonical)
    radio = [groups[6] | groups[7] for groups in lists]
    for groups, trees in zip(lists, tree_lists):
        groups[6].update(trees[6])
        groups[7].update(trees[7])
    # The two Route 16 tree groups use the same markers as their map headers.
    trees = generator["HEADBUTT_AREA_BY_FIELD"]
    check(trees["route16"][1] == "DEX_ROUTE_16_2" and
          trees["route16422"][1] == "DEX_ROUTE_16", "Route 16 tree markers")
    order = generator["parse_dex_area_order"](engine / "include/constants/pokedex.h")
    generated = generator["render"](lists, order)
    check(generated.encode() == read(build / "data/generated/PokedexAreaLists.inc"),
          "Engine habitat lists are stale")

    # The Pokédex puts alternate forms on the same map as their base species.
    base = {}
    for row in pokedex:
        species = canonical.get("SPECIES_" + row[-1])
        if species:
            base.setdefault(species, row)
    names = {"DEX_ROUTE_2": "Route 2 (south)", "DEX_ROUTE_2_2": "Route 2 (north)",
             "DEX_ROUTE_16_2": "Route 16 (new grass)", "DEX_CINNABAR_CITY": "Cinnabar Island",
             "DEX_DIGLETTS_CAVE": "Diglett’s Cave", "DEX_DRAGONS_DEN": "Dragon’s Den"}
    result = [["Dex", "Pokémon", "Area", "Regular times", "Special", "Species"]]
    for species, groups in enumerate(lists[1:], 1):
        for area in sorted(set.union(*groups)):
            mon = base[species]
            label = names.get(area, area[4:].replace("_", " ").title().replace(" Of ", " of ").replace("Mt ", "Mt. "))
            times = [t for i, t in enumerate(("Morning", "Day", "Night"))
                     if area in groups[i] or area in groups[i + 3]]
            methods = []
            if area in radio[species]:
                methods.append("Radio")
            if area in tree_lists[species][6] or area in tree_lists[species][7]:
                methods.append("Headbutt")
            special = ", ".join(methods)
            result.append([mon[0], mon[1], label, ", ".join(times), special, mon[-1]])
    return result


def tables():
    manifest = json.loads(read(HERE / "candidate.json"))
    check(manifest["status"] == "Unreleased preview", "Wrong build status")
    for folder, key in [(ROOT, "sources"), (HERE, "files")]:
        for name, digest in manifest[key].items():
            check(hashlib.sha256(read(folder / name)).hexdigest() == digest, name)
    data = {}
    check(set(manifest["files"]) == {p.name for p in HERE.glob("*.csv")}, "CSV inventory")
    for filename in sorted(manifest["files"]):
        path = HERE / filename
        header, *rows = list(csv.reader(io.StringIO(read(path).decode("utf-8"))))
        check(rows and all(len(row) == len(header) for row in rows), filename)
        data[path.stem] = [header, *rows]

    teams = defaultdict(list)
    for row in data["Trainers"][1:]:
        teams[row[0]].append(row)
    for key, party in teams.items():
        check(1 <= len(party) <= 6, key)
        check([int(m[4]) for m in party] == list(range(1, len(party) + 1)), key)
    check(len(teams) == 851, "Party count")
    rivals = data["Rivals"][1:]
    check(Counter(r[0] for r in rivals) == dict(zip("12345", [19, 24, 23, 11, 23])), "Rival rounds")
    for row in rivals:
        ids = re.findall(r"\d+", row[7])
        levels = [int(m[6]) for i in ids for m in teams[i]]
        check(all(teams[i] for i in ids) and (not row[8] or teams[row[8]]), row)
        check([min(levels), max(levels)] == list(map(int, row[4:6])), row)
    for row in data["Bonus-battles"][1:]:
        for col, level in [(6, 2), (7, 4)]:
            check(max(int(m[6]) for m in teams[row[col]]) == int(row[level]), row)
    check(len(data["Bonus-battles"]) == 27, "Bonus battles")
    dex = {r[-1] for r in data["Pokedex"][1:]}
    totals = Counter()
    for row in data["Wild"][1:]:
        check(row[-1] in dex, row)
        if row[8]:
            totals[tuple(row[:4])] += int(row[8].rstrip("%"))
    check(set(totals.values()) == {100}, "Slot probabilities")
    check(all(r[-1] in dex for r in data["Trainers"][1:]), "Trainer species")
    check(data["Habitats"] == habitats(data["Pokedex"][1:]), "Pokédex areas")
    return data


def bundle(data):
    html = read(HERE.parent / "Player-Guide/site/index.html").decode("utf-8")
    sprites = json.loads(re.search(r"window\.GUIDE_SPRITES=(\{.*?\});</script>", html)[1])
    icons = {Path(k).stem.upper(): v.split(",", 1)[1] for k, v in sprites.items()
             if k.startswith("Sprites/ColorIcons/")}
    check(all(i in icons for i in ("CHIKORITA", "CYNDAQUIL", "TOTODILE")), "Starter icons")
    payload = json.dumps({"tables": data, "icons": icons}, ensure_ascii=False,
                         separators=(",", ":")).replace("<", r"\u003c")
    template = read(HERE / "guide.template.html").decode("utf-8")
    check(template.count("__PAYLOAD__") == 1, "Template")
    files = {"index.html": template.replace("__PAYLOAD__", payload).encode("utf-8")}
    for path in sorted(HERE.glob("*.csv")):
        files["tables/" + path.name] = read(path)
    files["START-HERE.txt"] = (
        "Heartfelt Gold v1.1.0 | Unreleased preview\n\n"
        "Extract the ZIP and open index.html in your browser. The guide works offline.\n"
        "The tables folder contains the same data in CSV format. Story spoilers included.\n"
        "The guide reflects a test build. No game or patch is included.\n"
    ).encode()
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Rebuild the offline ZIP before checking")
    args = parser.parse_args()
    files = bundle(tables())
    if args.build:
        with zipfile.ZipFile(ARCHIVE, "w") as archive:
            for name, content in files.items():
                archive.writestr(zipfile.ZipInfo(name), content, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(ARCHIVE) as archive:
        check(sorted(archive.namelist()) == sorted(files), "ZIP inventory")
        for name, value in files.items():
            check(archive.read(name) == value, "Outdated ZIP entry " + name)
    print("Verified candidate hashes, teams, rounds, bonuses, wild slots, habitats and offline guide.")


if __name__ == "__main__":
    main()
