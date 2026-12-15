import os

ENTRY = (
    "La Vie, solid balm version (10.00g tin). On a 0.01g scale weigh beeswax "
    "2.50g and jojoba oil 5.50g, melt in a bain-marie, never direct heat. "
    "Off heat, stir in fragrance 2.00g: praline oil 0.50g, vanilla 0.40g, "
    "iris 0.25g, tonka bean 0.20g, jasmine 0.20g, orange blossom 0.15g, "
    "patchouli 0.10g, blackcurrant 0.10g, pear 0.10g. Stir 30 seconds, pour "
    "into a clean 10ml tin before a skin forms, leave uncovered 2 hours, then "
    "lid and rest 7 days dark. Swipe once on each wrist and neck; body heat "
    "lifts pear and blackcurrant first, praline stays. Too sweet after day 7? "
    "Next tin swap 0.10g praline for 0.10g iris. Keep the tin away from heat; "
    "if it sweats, re-melt in the bain-marie and let it set again. Patch test "
    "inside the elbow, wait 24 hours, skip it if skin itches or reddens."
)

assert 1 <= len(ENTRY) <= 800, len(ENTRY)
assert "\n" not in ENTRY and "  " not in ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
