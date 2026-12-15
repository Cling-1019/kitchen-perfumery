"""kitchen-perfumery: writes the entry line to entry.txt and echoes it."""

import os

LINE = (
    'La Vie-inspired kitchen blend (original, public notes only), 100 g '
    'total.' + "\n"
    "Weigh: perfumer's alcohol 76 g, dipropylene glycol 8 g, blackcurrant "
    'bud absolute 1.2 g, pear accord 2.5 g, iris butter 1.8 g, jasmine '
    'absolute 2 g, orange blossom absolute 1 g, praline accord 2.5 g, '
    'vanilla absolute 2 g, patchouli oil 1.5 g, tonka bean absolute 1.5 g.' + "\n"
    'Mix: dissolve the absolutes and iris butter in the glycol in a clean '
    'glass bottle, add the accords and patchouli, then the alcohol. Cap, '
    'shake 30 seconds, rest 24 hours in the dark, shake again.' + "\n"
    'Macerate 3 weeks in the dark, shaking every few days; chill overnight, '
    'filter through a coffee filter into a spray bottle.' + "\n"
    'Safety: patch-test on the inner elbow and wait 24 hours before '
    'wearing; stop if it itches or reddens.'
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
