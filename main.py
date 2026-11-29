"""Entry point for the news-image entry.

Copies the pre-rendered front-page image (entry.png, which lives next to
this script) into the output directory named by MAKEFUN_OUTPUT_DIR.

Standard library only. The copy is byte-exact: the image is never decoded
or re-encoded, so the file the grader receives is identical to the one
in this repository.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"


def resolve_source() -> str:
    """Return the absolute path of the image sitting beside this script."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, SOURCE_NAME)


def verify_copy(source: str, destination: str) -> bool:
    """Check the destination exists and is the same size as the source."""
    try:
        return (os.path.isfile(destination)
                and os.path.getsize(destination) == os.path.getsize(source))
    except OSError:
        return False


def resolve_output_dir() -> str:
    """Return the output directory, defaulting to the working directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return out_dir
    return os.getcwd()


def main() -> int:
    source = resolve_source()
    out_dir = resolve_output_dir()
    destination = os.path.join(out_dir, SOURCE_NAME)

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir!r}: {exc}",
              file=sys.stderr)
        return 1

    try:
        shutil.copyfile(source, destination)
    except FileNotFoundError:
        print(f"error: source image not found: {source!r}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: cannot copy {source!r} to {destination!r}: {exc}",
              file=sys.stderr)
        return 1

    if not verify_copy(source, destination):
        print(f"error: copy verification failed for {destination!r}",
              file=sys.stderr)
        return 1

    size = os.path.getsize(destination)
    print(f"wrote {destination} {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
