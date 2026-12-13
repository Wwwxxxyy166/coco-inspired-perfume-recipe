"""Entry for a make.fun competition."""

import os

ENTRY = "Inspired-by blend (10 ml): 6 ml perfumer's alcohol, 1.5 ml bergamot oil, 1 ml sweet orange, 0.6 ml rose absolute, 0.5 ml jasmine, 0.4 ml patchouli, 0.3 ml vetiver, 0.4 ml vanilla, 0.3 ml white musk; rest 14 days in the dark, shake daily, then top up with alcohol. Bright citrus first, a soft rose-jasmine heart, and a warm musky base."
MAX_CHARS = 800

def validate():
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"Entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit.")


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
