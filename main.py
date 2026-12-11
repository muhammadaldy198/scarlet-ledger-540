# SPDX-License-Identifier: MIT
"""Write the redo9 Baccarat Rouge 540 home recipe to /output/entry.txt."""

import os

TEXT = (
    "Scale-up 15% spray, 10ml wearable: syringe base-first into a dark bottle — ambroxan 10% solution 0.45ml, cedarwood oil 0.15ml, fir balsam absolute 0.12ml, oakmoss absolute 0.08ml, sugar cane accord 0.15ml (base 0.95ml); amberwood oil 0.30ml, ambergris tincture 0.15ml (heart 0.45ml); jasmine sambac absolute 0.03ml, saffron tincture 0.07ml last, small on purpose so it lifts instead of going medicinal (top 0.10ml; materials from a perfumery supplier). Materials total 0.95+0.45+0.10 = 1.50ml; add 8.50ml perfumer's alcohol (10.00ml total). Cap, shake gently once a week, rest dark 4 weeks at 20-22C; chill 4C 24h, filter through coffee paper into a clean dark spray bottle. Patch-test forearm 24h before wearing it neat as mixed — no second dilution step; two sprays on pulse points, keep from eyes and flame; store capped, dark, upright; settled when clear after the chill and a wrist spray smells rounded, not harsh alcohol."
    # ponytail: direct-to-wear 15% scale-up is the new form vs redo8 concentrate+roller; sums recomputed in evidence
)


def main() -> None:
    path = "/output/entry.txt"
    # ponytail: the sandbox supplies /output; makedirs keeps a clean local run working too
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)  # no trailing newline: the recipe ends at its last instruction


if __name__ == "__main__":
    main()
