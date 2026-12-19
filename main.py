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


CHAR_LIMIT = 280


def check_message(text: str) -> str:
    if not text.strip():
        raise SystemExit("fridge message must not be blank")
    if len(text) > CHAR_LIMIT:
        raise SystemExit(f"fridge message is {len(text)} chars, over the {CHAR_LIMIT} limit")
    if text.count(".") != 1:
        raise SystemExit("fridge message must be exactly one sentence")
    return text


def main() -> None:
    message = check_message(compose_message())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(message)
    with open(path, encoding="utf-8") as fh:
        if fh.read() != message:
            raise SystemExit("written fridge message does not match the composed line")
    print(f"wrote {len(message)} chars to {path}")


if __name__ == "__main__":
    main()
