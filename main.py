"""Write the umbrella excuse entry to entry.txt in the output directory."""

import os

ENTRY = "I did not vanish; I accepted a promotion to indoor plant support at the cafe, where nobody opens me indoors, points me at strangers, or forgets me in a taxi."


def output_dir():
    """Prefer the grader's /output, fall back to a local output/ folder."""
    # Try the absolute grader path first, then a relative fallback.
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
