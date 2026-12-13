# final revised
import os

ENTRY = """Coco Mademoiselle, home-blended: an 18% eau de parfum from the public notes (Sicilian orange and bergamot on top; May rose, jasmine and lychee in the heart; patchouli, vetiver, vanilla and white musk in the base). Original inspired-by recipe, not the commercial formula.

Materials (perfumery suppliers / Amazon / Etsy): bergamot oil FCF (furanocoumarin-free, so it will not sunburn skin), sweet orange oil, rose absolute or a rose base, jasmine absolute or jasmine oil, lychee fragrance oil, patchouli oil (light), vetiver oil, vanilla absolute or vanillin, white musk oil (galaxolide or ambrettolide type), DPG, perfumer's alcohol (190-proof Everclear works), 30 ml amber spray bottle, 0.01 g scale, pipettes.

Concentrate, by weight (10 g): bergamot FCF 1.8 g (18%), sweet orange 1.2 g (12%), rose 1.0 g (10%), jasmine 0.8 g (8%), lychee oil 0.7 g (7%), patchouli 1.4 g (14%), vetiver 0.6 g (6%), vanilla 0.9 g (9%), white musk 1.2 g (12%), DPG 0.4 g (4%).

Order: (1) Base first — patchouli, vetiver, vanilla, white musk, DPG; rest 24 hours so the earthiness settles. (2) Heart — rose, jasmine, lychee. (3) Top last — bergamot and orange, added at the end so the citrus stays sparkling. (4) Dilute 5.4 g concentrate + 24.6 g alcohol = 30 g at 18%.

Maceration: 2-3 weeks dark at room temperature, shake every few days; citrus rounds into the rose in week two. Chill 24 hours and coffee-filter if hazy.

Wear/store: 2-3 sprays on pulse points, do not rub; 6-9 hours, office-safe after the first hour. Store upright, cool and dark, away from flame. Patch-test 24 hours first; even FCF bergamot deserves respect in strong sun, so apply under clothing on beach days. Avoid broken skin; stop if irritation appears."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
