"""Remove level-script entries that call a script their map does not have.

The Embedded Tower rooms and map 553 use script files with one or two scripts, but their
level-script headers still start script 3 or 4. The game then runs whatever bytes follow
the script table and freezes on entry. Run this on the script archive (a/0/1/2) of a build.
"""

import argparse
import struct
from pathlib import Path

import ndspy.narc

# level-script member -> (expected contents, replacement). 04 = run on map load.
FIXES = {
    394: ("020200000004030000000000", "040200000000000000000000"),  # Embedded Tower, Groudon
    395: ("020200000004030000000000", "040200000000000000000000"),  # Embedded Tower, Kyogre
    396: (  # Embedded Tower, Rayquaza
        "010b0000000403000000020400000000f940050002000000",
        "040200000000000000000000000000000000000000000000",
    ),
    992: ("020400000000", "000000000000"),  # map 553
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="script archive to fix in place")
    args = parser.parse_args()

    archive = ndspy.narc.NARC(args.archive.read_bytes())
    changed = 0
    for member, (old_hex, new_hex) in FIXES.items():
        old, new = bytes.fromhex(old_hex), bytes.fromhex(new_hex)
        current = bytes(archive.files[member])
        if current[: len(new)] == new:
            continue
        if current[: len(old)] != old:
            raise SystemExit(f"Member {member} is not the expected header: {current.hex()}")
        archive.files[member] = new + current[len(old) :]
        changed += 1

    if changed:
        args.archive.write_bytes(archive.save())
    print(f"Fixed {changed} of {len(FIXES)} level-script headers in {args.archive}.")


if __name__ == "__main__":
    main()
