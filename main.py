"""Smart-fridge group-chat entry.

Composes the fridge's 2 AM message and stores it as entry.txt
inside MAKEFUN_OUTPUT_DIR (or /output when unset).
"""

import os


def compose_message() -> str:
    opening = "2 AM, opening number four:"
    scene = "he stared at the same three pickles for a full minute,"
    punch = "then closed me like the pickles were the ones who disappointed him."
    return " ".join((opening, scene, punch))


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(compose_message())


if __name__ == "__main__":
    main()
