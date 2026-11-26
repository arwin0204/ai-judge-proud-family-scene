"""Make the AI Judge Feel Proud: A Family Scene.

Writes one short family scene (one line, 203 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the text is a fixed
constant, so every run produces byte-identical output.

The scene: a small domestic moment, warm, funny and heartfelt, with
one specific detail (the fourth plate) and a wry turn (three streets
away) -- the kind of line that would make a proud judge smile.
"""

import os
import sys

SCENE = (
    "Dad still sets a fourth plate every night, even though my sister "
    "moved out two years ago. 'In case she smells the cooking,' he says, "
    "and none of us has the heart to tell him she lives three streets away."
)

MAX_CHARS = 280
ENTRY_FILENAME = "entry.txt"


def main() -> int:
    if not (1 <= len(SCENE) <= MAX_CHARS):
        print(f"scene is {len(SCENE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not SCENE.strip():
        print("scene is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SCENE)

    print(f"wrote {len(SCENE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
