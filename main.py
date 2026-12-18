import os

RECIPE = (
    "Black Opium-inspired kitchen perfume (30g batch, 20% scent)\n"
    "Weigh on a 0.1g kitchen scale into a clean amber bottle: "
    "190-proof vodka or perfumer's alcohol 24.0g, vanilla absolute 1.6g, "
    "coffee absolute 1.4g, jasmine absolute 0.8g, orange blossom absolute 0.6g, "
    "pear fragrance oil 0.5g, patchouli oil 0.4g, cedarwood oil 0.4g, "
    "pink pepper oil 0.3g.\n"
    "Cap and swirl gently until blended. Macerate sealed in a dark cupboard "
    "21 days, shaking briefly daily, then cure undisturbed 7 more days. "
    "Decant into a spray bottle, leaving any sediment behind.\n"
    "Check each oil's supplier skin-safe limit before use. "
    "Patch-test one spray inside your elbow; wait 24 hours and stop if redness "
    "or itching appears. Keep away from flames and eyes; never ingest."
)

INGREDIENT_GRAMS = (24.0, 1.6, 1.4, 0.8, 0.6, 0.5, 0.4, 0.4, 0.3)
assert abs(sum(INGREDIENT_GRAMS) - 30.0) < 1e-9, "ingredients must total 30.0g"
assert len(RECIPE.split()) <= 150, "recipe exceeds 150 words"
assert 1 <= len(RECIPE + "\n") <= 1000, "entry.txt outside the 1-1000 character gate"

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
except OSError:
    pass

print(RECIPE)
