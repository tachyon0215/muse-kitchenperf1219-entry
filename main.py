#!/usr/bin/env python3
"""Write the Black Opium-inspired beginner perfume recipe entry."""

import os

ENTRY = """Black Opium-inspired beginner perfume (30.0g, 20% concentrate; coffee and vanilla lead, white flowers over patchouli-cedar)
Ingredients: perfumer's alcohol 24.0g, vanillin 1.8g, coffee absolute 1.2g, jasmine absolute 0.9g, orange blossom absolute 0.6g, patchouli oil 0.5g, cedarwood oil 0.5g, pink pepper oil 0.3g, pear accord (ethyl 2-methylbutyrate, 10% in alcohol) 0.2g.
1) Tare a clean glass bottle on a 0.1g scale. Add alcohol and vanillin; warm the capped bottle in hand-hot water, swirling until dissolved (never over flame).
2) Pipette in the absolutes and oils one by one, swirling; cap and shake 30 seconds.
3) Macerate cool and dark 14 days, shaking daily the first week; cure 7 more days undisturbed. If sediment forms, paper-filter, rest 48 hours, then bottle, label and date.
Safety: patch-test 1 drop on the inner elbow; wait 24-48 hours. Stop if redness or itching appears. Avoid eyes, broken skin and flames; keep from children. Personal use only."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))
    print(ENTRY)


if __name__ == "__main__":
    main()
