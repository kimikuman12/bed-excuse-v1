"""The excuse your bed gave for not letting you get up."""

import os

LINE = "My bed says we had a deal: it holds my dreams hostage until my alarm pays the 7 a.m. ransom."


def main() -> None:
    print(LINE)
    try:
        if os.path.isdir("/output"):
            with open("/output/entry.txt", "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
