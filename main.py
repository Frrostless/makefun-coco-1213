# v2 revised
import os

ENTRY = """Coco Mademoiselle at home, beginner drops version (10 ml). Built only from the public notes: Sicilian orange, bergamot, May rose, jasmine, lychee, patchouli, vetiver, vanilla, white musk. An original inspired-by blend a first-timer can mix with kitchen equipment.

Buy small bottles: bergamot essential oil (look for "FCF" on the label), sweet orange oil, rose fragrance oil, jasmine fragrance oil, lychee fragrance oil, patchouli oil, vetiver oil, vanilla fragrance oil, white musk oil, perfumer's alcohol or 190-proof Everclear, a 10 ml glass spray bottle and pipettes. Amazon and craft stores carry all of it.

Drops (20 drops ≈ 1 ml): white musk 24, patchouli 26, vanilla 18, vetiver 10, rose 20, jasmine 16, lychee 14, bergamot FCF 34, sweet orange 22. That is about 9.2 ml of oils — too strong neat, so use half the drops (about 4.6 ml) and fill the 10 ml bottle with alcohol: roughly 15% eau de parfum once settled, bright but wearable.

Order: musk, patchouli, vanilla, vetiver first; swirl and wait a day. Then rose, jasmine, lychee. Citrus absolutely last, alcohol poured slowly down the glass.

Macerate 2 weeks in a dark cupboard, shake daily the first week. Day one smells like orange cleaner; day fourteen smells like a department-store counter — patience is the main ingredient.

Two sprays on wrists and neck; store away from sun and heat, keep from flame. Patch-test 24 hours, keep off broken skin, and choose FCF bergamot so summer sun does not mark your skin."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
