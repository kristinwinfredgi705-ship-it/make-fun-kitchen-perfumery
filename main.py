"""Write the Kitchen Perfumery entry text to the output directory.

Deterministic and offline: the recipe is fixed below and the only
effect is writing entry.txt, creating the output folder if needed.
"""

import os

ENTRY = """Sweet Dusk, inspired by La Vie Est Belle — 10.00 g, 16% oils
Need: 0.01 g pocket scale, 15 ml amber spray bottle, glass, funnel, pipettes; fragrance oils, not food flavouring.
Top: pear 0.25 g, blackcurrant 0.15 g.
Heart: iris 0.30 g, jasmine 0.15 g, orange blossom 0.15 g.
Base: praline accord 0.20 g, vanilla 0.20 g, tonka bean 0.10 g, patchouli 0.10 g.
Perfumer's alcohol: 8.40 g.
1. Tare a glass on the scale. Add base, heart, then top, taring after each; clean pipette per scent.
2. Add alcohol, funnel into bottle, fit sprayer, shake 30 seconds. Label and date it.
3. Macerate 14 days in a dark cupboard, shaking daily in week one: juicy fruit, powdery iris flowers, then praline-vanilla warmth.
Patch test: dab inside your elbow, wait 24 hours; do not wear if it itches or reddens.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
