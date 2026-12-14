"""A battery at three percent delivers its verdict in a single line."""

import os
from pathlib import Path

VERDICT = (
    "3% left. You ignored my charger for six hours of strangers arguing, "
    "then called ME unreliable in the group chat you can't open."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(VERDICT + "\n", encoding="utf-8")
    print(VERDICT)


if __name__ == "__main__":
    main()
