"""Write the umbrella excuse entry to /output/entry.txt."""

# Entry: the umbrella's excuse — it took a cafe job as indoor plant support.

import os

ENTRY = 'I did not vanish; I accepted a promotion to indoor plant support at the cafe, where nobody opens me indoors, points me at strangers, or forgets me in a taxi.'


def output_dir():
    """Pick the first writable output directory, /output first."""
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
