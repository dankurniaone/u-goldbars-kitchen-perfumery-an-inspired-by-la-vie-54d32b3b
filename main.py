import os

TEXT = (
    "La Vie, kitchen version (10.00g spray). Tare a small beaker on a 0.01g "
    "scale and weigh into it, base first so the sweet part sets the frame: "
    "praline oil "
    "0.50g, vanilla 0.40g, tonka bean 0.20g, patchouli 0.10g. Stir 30 seconds. "
    "Heart next: iris 0.25g, jasmine 0.20g, orange blossom 0.15g. Stir again. "
    "Top last, it fades fastest: blackcurrant 0.10g, pear 0.10g. That is 2.00g "
    "of scent. Add 190-proof perfumer's alcohol 8.00g, stir one minute, "
    "funnel into a clean 10ml spray bottle and shake. Rest it 14 days in a "
    "dark cupboard, "
    "shake once a day for the first week, smell a paper strip on day 7 and day "
    "14 before wearing it. Patch test first: one spray inside the elbow, wait "
    "24 hours, and skip it if the skin itches or reddens."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(TEXT) <= 800:
        raise SystemExit(f"entry length {len(TEXT)} outside gate 1-800")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
