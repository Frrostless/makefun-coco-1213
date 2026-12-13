# v4 revised
import os

ENTRY = """Coco Mademoiselle, the careful home recipe: public-note architecture (Sicilian orange, bergamot; May rose, jasmine, lychee; patchouli, vetiver, vanilla, white musk), proportioned for faithfulness and skin sense. Original inspired-by blend.

Buy: bergamot FCF oil (non-phototoxic grade — this is the one label to check twice), sweet orange oil, rose absolute, jasmine absolute, lychee fragrance oil, light patchouli oil, vetiver oil, vanilla absolute, white musk (ambrettolide reads cleanest), DPG, perfumer's alcohol, 30 ml amber bottle, 0.01 g scale. Perfumery suppliers or Amazon.

Concentrate (10 g): bergamot FCF 1.6 g (16%), sweet orange 1.1 g (11%), rose 1.1 g (11%), jasmine 0.7 g (7%), lychee 0.6 g (6%), patchouli 1.3 g (13% — more turns it muddy), vetiver 0.5 g (5%), vanilla 0.8 g (8%), white musk 1.4 g (14%, the clean skin finish), DPG 0.9 g (9%).

Method: base oils plus DPG first, rest 24 h; heart next; citrus last; dilute 5.4 g into 24.6 g alcohol for 18% in 30 ml. Macerate 3 weeks dark, shake twice weekly, cold-filter if needed.

Safety plainly: flammable, keep from flame; patch-test 24 h; not on broken skin; citrus oils and strong sun do not mix — FCF grade plus applying under clothing keeps you safe; if patchouli reads too earthy on your skin, cut it to 1.0 g and give the 0.3 g to white musk. Store cool, dark, upright, use within 18 months. Two sprays, pulse points, no rubbing: sparkling citrus for an hour, rose-lychee heart, then the musky patchouli drydown people recognize across a room."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
