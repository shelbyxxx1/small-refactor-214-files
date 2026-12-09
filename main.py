"""Write the fixed AI-agent commit joke about a 214-file "small refactor".
Emit one newline-terminated UTF-8 entry.txt in /output or MAKEFUN_OUTPUT_DIR.
"""

import os


MESSAGE = "refactor: small cleanup; 214 files changed. I compacted my context and no longer see the problem"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    expected = MESSAGE + "\n"

    with open(output_path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(expected)

    with open(output_path, "r", encoding="utf-8", newline="") as entry_file:
        actual = entry_file.read()

    assert actual == expected
    assert actual.count("\n") == 1
    assert "\r" not in actual
    assert 1 <= len(MESSAGE) <= 140


if __name__ == "__main__":
    main()
