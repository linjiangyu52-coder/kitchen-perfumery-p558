"""Write the Kitchen Perfumery entry text to /output/entry.txt."""

import os

# Fragrance materials in grams; 3.60 g scent + 16.40 g alcohol = 20.00 g.
MATERIALS = {
    "vanilla absolute": 1.10,
    "coffee CO2 extract": 0.85,
    "cedarwood oil": 0.45,
    "patchouli oil": 0.35,
    "jasmine absolute": 0.25,
    "orange blossom absolute": 0.20,
    "pear accord": 0.30,
    "pink pepper oil": 0.10,
}
ALCOHOL_G = 16.40

ENTRY = """Pear-First Espresso Vanilla (inspired by Black Opium), 20.00 g, about 18% scent
Weigh on a 0.01 g scale into a clean glass bottle, base first:
Base: vanilla absolute 1.10 g, coffee CO2 extract 0.85 g, cedarwood oil 0.45 g, patchouli oil 0.35 g.
Heart: jasmine absolute 0.25 g, orange blossom absolute 0.20 g.
Top: pear accord 0.30 g, pink pepper oil 0.10 g.
Add perfumer's alcohol (190-proof ethanol) 16.40 g. Total 20.00 g.
Steps: stand thick coffee/vanilla in warm (not hot) water to pour. Add base, heart, top; swirl 1 minute. Add alcohol, cap, shake 30 seconds, label with date. Macerate cool and dark 14 days, shaking daily week one, then cure undisturbed 7 days. If cloudy, filter once through a paper coffee filter into a spray bottle.
Safety: gloves, ventilation, keep from flames (flammable). Check each supplier's IFRA skin limit; lower any ingredient over it, top up with alcohol. Patch-test inside the elbow 24 hours; skip use if it itches/reddens. Avoid eyes/broken skin."""

def main() -> None:
    total = sum(MATERIALS.values()) + ALCOHOL_G
    assert abs(total - 20.00) < 1e-9, total
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
