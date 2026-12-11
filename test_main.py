# SPDX-License-Identifier: MIT
"""Checks for the redo9 survivor Baccarat Rouge 540 recipe (assert script)."""

from main import TEXT

PUBLIC_NOTES = [
    "saffron", "jasmine", "amberwood", "ambergris",
    "fir balsam", "cedarwood", "ambroxan", "oakmoss",
]

assert 1 <= len(TEXT) <= 1000, f"char count {len(TEXT)} out of gate 1-1000"
assert TEXT.strip(), "must not be only whitespace"
TEXT.encode("utf-8").decode("utf-8")  # UTF-8 round-trip
low = TEXT.lower()
for note in PUBLIC_NOTES:
    assert note in low, f"public note missing: {note}"
assert "sugar cane accord" in low, "sugar cane note must be named with form"
assert "scale-up 15% spray" in low, "direct wearable form must open the recipe"
assert "10ml wearable" in low, "final wearable volume must be stated"
assert "ambroxan 10% solution 0.45ml" in low, "ambroxan strength and form must be explicit"
assert "saffron tincture 0.07ml last" in low, "saffron dose and order-last handling must be explicit"
assert "perfumery supplier" in low, "sourcing must be stated"
assert "base 0.95ml" in low and "heart 0.45ml" in low and "top 0.10ml" in low, "layer subtotals must be stated"
assert "0.95+0.45+0.10 = 1.50ml" in low, "materials total must add up in text"
assert "20-22c" in low and "4c 24h" in low, "temperatures must be explicit"
assert "4 weeks" in low, "maceration time must be stated"
assert "coffee paper" in low, "filter medium must be a household-namesake"
assert "patch-test forearm 24h" in low, "patch test must be stated"
assert "two sprays on pulse points" in low, "application dose must be stated"
assert "keep from eyes and flame" in low, "safety warning must be stated"
assert "store capped, dark, upright" in low, "storage must be stated"
assert "settled when clear" in low, "settle test must be stated in plain words"
assert "wrist spray smells rounded" in low, "settle smell test must be stated"
assert TEXT.endswith("harsh alcohol."), "settle test must be the final words"
print(f"OK survivor {len(TEXT)} chars: {TEXT}")
