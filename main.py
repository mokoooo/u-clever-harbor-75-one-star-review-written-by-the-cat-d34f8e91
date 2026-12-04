"""Write the cat's one-star review to the grader's output directory.

The review itself is finished work, kept here as a single constant. This
program does not compose anything: it checks that the text is inside the
competition's limits (UTF-8, 1 to 130 characters, not only whitespace),
then sets its exact bytes down as ``entry.txt`` in the output directory
and reads the copy back to prove it matches the original byte for byte.
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "One star. His keyboard is my desk, his lap my chair, "
    "yet he feeds me late and calls it work. I quit. No purr.\n"
)

OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 130
READABLE_BY_ALL = 0o644


def fail(message):
    """Report a clean, named failure and stop with a non-zero exit."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def verify_mode(target):
    """Fail unless the written file is readable by every user.

    The grader reads the output as a different user, so a file left
    with a restrictive mode is as unusable as a missing one. The
    chmod in write_review should have set this; this check proves
    it took effect instead of assuming it did.
    """
    try:
        mode = target.stat().st_mode & 0o777
    except OSError as exc:
        fail(f"could not stat {target}: {exc}")
    if mode != READABLE_BY_ALL:
        fail(
            f"{target} has mode {oct(mode)}, expected "
            f"{oct(READABLE_BY_ALL)}"
        )


def checked_text():
    """Return the review as bytes, after enforcing the gate limits."""
    try:
        data = REVIEW.encode("utf-8")
    except UnicodeEncodeError:
        fail("review text is not valid UTF-8")
    chars = len(REVIEW)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        fail(
            f"review is {chars} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} character limit"
        )
    if not REVIEW.strip():
        fail("review is only whitespace")
    return data


def write_review(out_dir):
    """Write entry.txt atomically into out_dir and verify the copy."""
    data = checked_text()
    target = out_dir / OUTPUT_NAME
    staging = out_dir / (OUTPUT_NAME + ".tmp")
    try:
        staging.write_bytes(data)
        os.replace(staging, target)
        os.chmod(target, READABLE_BY_ALL)
        verify_mode(target)
    except OSError as exc:
        try:
            staging.unlink(missing_ok=True)
        except OSError:
            pass
        fail(f"could not write {target}: {exc}")
    try:
        if target.read_bytes() != data:
            fail(f"written {target} does not match the review")
    except OSError as exc:
        fail(f"could not read back {target}: {exc}")
    return target


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fail(f"could not create output directory {out_dir}: {exc}")
    target = write_review(out_dir)
    print(f"wrote {target} ({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
