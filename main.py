"""Write the Good Girl inspired-by kitchen perfumery recipe."""

import os

RECIPE = """Good Girl, Inspired — 30 g kitchen spray (15% scent)
Weigh skin-safe absolutes on a 0.1 g scale into a clean glass spray bottle:
Heart: tuberose absolute 0.5 g, jasmine sambac absolute 0.6 g.
Middle: coffee absolute 0.6 g, cacao absolute 0.5 g.
Sweet base: almond absolute 0.7 g, tonka bean absolute 0.8 g, vanilla absolute 0.8 g.
Carrier: perfumer's alcohol 25.5 g. Total 30.0 g.
1) Add base, then middle, then heart; swirl 30 seconds after each group. 2) Pour in alcohol slowly, cap and shake gently 1 minute. Work ventilated, wear gloves, keep away from flames. 3) Label with the date. Macerate in a cool dark cupboard 14 days, shaking 10 seconds daily for the first 7 days, then leave undisturbed. Cure 2 weeks before use (4 weeks for a rounder sweet base).
Patch test: spray once on inner elbow, wait 24 hours; do not use if redness, itching or burning occurs. Avoid eyes, broken skin and children. Use 1-2 sprays on pulse points."""


def main():
    # The gate accepts 1..1000 characters; fail loudly rather than
    # ever writing an over-length recipe if the text is edited later.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
