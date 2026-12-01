# /// script
# requires-python = ">=3.10"
# dependencies = ["pyubx2"]
# ///

import argparse
import json
import sys
from pathlib import Path

from pyubx2 import UBX_CONFIG_DATABASE


# u-blox D9 QZS 1.01 interface description, §3.9.3.
EXTRA_KEYS = {
    0x2091033B: "CFG-MSGOUT-UBX_RXM_QZSSL6_UART1",
    0x2091033D: "CFG-MSGOUT-UBX_RXM_QZSSL6_USB",
}


def main():
    parser = argparse.ArgumentParser(
        description="Sort the items in a u-center 2 UCF file by configuration key name."
    )
    parser.add_argument("ucf", type=Path, help="input .ucf file")
    args = parser.parse_args()

    with args.ucf.open(encoding="utf-8-sig") as source:
        config = json.load(source)

    names = EXTRA_KEYS | {
        key: name.replace("_", "-", 2)
        for name, (key, _) in UBX_CONFIG_DATABASE.items()
    }
    unknown_keys = set()

    def sort_key(item):
        key = int(item["key"], 16)
        layer = item["layer"]
        name = names.get(key)
        if name is None:
            unknown_keys.add(key)
            return (True, "", key, layer)
        return (False, name, 0, layer)

    config["items"].sort(key=sort_key)
    for key in sorted(unknown_keys):
        print(f"Warning: Unknown configuration key: {key:#010x}", file=sys.stderr)

    output = args.ucf.with_name(f"{args.ucf.stem}_sorted.ucf")
    with output.open("x", encoding="utf-8") as destination:
        json.dump(config, destination, ensure_ascii=False, indent=4)
        destination.write("\n")


if __name__ == "__main__":
    main()
