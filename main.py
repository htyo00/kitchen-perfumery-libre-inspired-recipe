import os

ENTRY = """Libre-inspired kitchen perfume, one 20g bottle, 15% fragrance (original, not the proprietary formula)
Undiluted cosmetic-grade oils/accords; 30ml spray bottle, 0.01g scale; obey supplier IFRA/allergen limits. Perfumer's alcohol 17.00g.
Top: lavender oil 0.30g, mandarin oil 0.45g, blackcurrant accord 0.15g, petitgrain oil 0.25g.
Heart: lavender oil 0.35g more, orange blossom accord 0.45g, jasmine accord 0.35g.
Base: vanilla accord 0.25g, cedarwood oil 0.20g, musk accord 0.15g, ambergris accord (ambroxan) 0.10g.
Mix: tare bottle; add alcohol, base, heart, top; cap, swirl 1 minute. Macerate dark 14 days, swirl daily week 1, rest 2 days. Label/date bottle.
Patch test: 1 spray, inner elbow, wait 24 hours; don't use if redness/itching/burning. Flammable: avoid flames, eyes, broken skin."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
