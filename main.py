import os

ENTRY = (
    "La Vie by accords, 10ml spray. Weigh three vials on a 0.01g scale. "
    "Sweet: praline 0.55g, vanilla 0.40g, tonka 0.20g, patchouli 0.10g. "
    "Floral: iris 0.30g, jasmine 0.20g, orange blossom 0.15g. "
    "Fruit: pear 0.12g, blackcurrant 0.08g. "
    "Top each vial with perfumer's alcohol to 3.00g, cap, rest 48 hours "
    "in the dark, shaking daily. Dip a strip in each; smell at 1, 10 and "
    "60 minutes. Blend into a 10ml atomiser: all the Sweet, 80% of the "
    "Floral, 60% of the Fruit, then alcohol to 10.00g (about 19% "
    "fragrance). Rest 14 days dark and cool, shake daily. Two sprays: "
    "neck, wrist. Too sweet? Add the leftover Floral in 0.10g steps. Too "
    "sharp? Rest 7 more days before judging. Label with the blend date. "
    "Patch test the inner elbow, "
    "wait 24 hours; skip it if skin itches. Keep away from flame and eyes."
)


def main():
    assert 1 <= len(ENTRY) <= 800
    assert "  " not in ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
