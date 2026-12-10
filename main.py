"""Session-expired one-liner for make.fun.

Writes exactly one line (at most 199 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: the "your session has expired,
please log in again" notice, rewritten to be as funny and as
painful as possible. No network, no randomness, no clock:
two runs always produce the same file.
"""

import os

LINE = (
    "Your session expired mid-sentence, taking your unsaved work "
    "with it. Log in again and try to remember the paragraph you "
    "were so sure you would never forget."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
