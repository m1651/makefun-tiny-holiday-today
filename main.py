"""Tiny holiday entry for a make.fun one-liner competition."""

import os


HOLIDAY = (
    "Tiny Detour Day — take one unnecessary, pretty street on purpose "
    "today; arrive exactly as late as wonder requires."
)


def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(HOLIDAY + "\n")
    except OSError:
        # Local testing fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(HOLIDAY + "\n")
    print(HOLIDAY)
    print(len(HOLIDAY))


if __name__ == "__main__":
    main()
