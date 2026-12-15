import os
from pathlib import Path

RECIPE = {
    "top": [("blackcurrant", 8), ("pear", 7)],
    "heart": [("iris", 15), ("jasmine", 12), ("orange blossom", 8)],
    "base": [("praline", 18), ("vanilla", 14), ("patchouli", 8), ("tonka", 10)],
}


def build_entry():
    total = sum(g for notes in RECIPE.values() for _, g in notes)
    lines = [f"Kitchen Perfumery: Sweet Iris, inspired by La Vie Est Belle ({total}g total)"]
    for layer, notes in RECIPE.items():
        parts = ", ".join(f"{name} {grams}g" for name, grams in notes)
        lines.append(f"{layer.capitalize()}: {parts}")
    lines.append(
        "Warm the praline gently, stir base notes into perfumer's alcohol, add heart, then top; "
        "cap tightly and macerate 14 days in a dark cupboard, shaking gently daily. "
        "Rest 2 more days, strain if cloudy, decant into a clean spray bottle."
    )
    lines.append("Patch-test on inner elbow for 24 hours before wearing; stop if irritated.")
    return "\n".join(lines)


def main():
    text = build_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
