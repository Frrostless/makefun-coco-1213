# v5 revised
import os

ENTRY = """Coco Mademoiselle by the calendar: a staged home recipe from the public notes (Sicilian orange and bergamot; May rose, jasmine, lychee; patchouli, vetiver, vanilla, white musk). Original inspired-by formula — staging is what separates it from a one-day mix.

Materials: bergamot FCF oil, sweet orange oil, rose absolute, jasmine absolute, lychee fragrance oil, light patchouli oil, vetiver oil, vanilla absolute, white musk oil, DPG, perfumer's alcohol, 30 ml amber bottle, 0.01 g scale, pipettes (perfumery shops / Amazon).

Day 0, base: 1.4 g patchouli, 0.6 g vetiver, 0.9 g vanilla, 1.2 g white musk, 0.4 g DPG. Seal for 5 days; raw patchouli is all cellar until it marries the musk.
Day 5, heart: add 1.0 g rose, 0.8 g jasmine, 0.7 g lychee. The lychee is the secret handshake — it makes the rose smell young instead of soapy. Rest 3 days.
Day 8, top: add 1.8 g bergamot FCF and 1.2 g sweet orange. Citrus added on day 0 would be flat by bottling; added now it sparkles.
Day 10, dilution: 5.4 g concentrate + 24.6 g perfumer's alcohol = 30 ml at 18%.
Days 10-24, maceration: dark cupboard, shake every few days; chill and coffee-filter on day 24 if hazy. Concentrate totals 10 g.

Wear 2-3 sprays on pulse points, 6-9 hours. Store upright, cool, dark, away from flame. Patch-test 24 hours, avoid broken skin, FCF bergamot only for sun safety. Same cost as a rushed mix, a tier closer to the counter."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
