"""Write one home recipe line (192 chars, gate max 200) to /output/entry.txt."""

import os

LINE = (
    "Champorado: stir tablea cocoa into sticky rice until glossy and "
    "steaming, then pour cold evaporated milk in one slow spiral "
    "\u2014 fudgy, salty-sweet, with crispy tuyo beside it for the plot twist."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
