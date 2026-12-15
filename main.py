"""Write one reusable same-face AI image formula to /output/entry.txt."""

import os

ENTRY = """SAME-FACE: paste FACE+STYLE verbatim; change only [slots].
FACE: Mira,34,long-oval,high cheekbones,narrow chin;wide-set almond hazel eyes,straight dark brows,scar through left brow;straight nose,full lower lip,mole right cheek;warm-brown skin,visible pores;black centre-part hair to collarbone,clean hairline.
STYLE+LIGHT: editorial,fine 35mm grain,muted teal/amber/cream only;soft key upper-left 45°,amber rim right,soft deep shadows,4300K,low saturation,no gloss.
TEMPLATE:"[FACE],[STYLE+LIGHT],[SCENE],[POSE=relaxed 3/4,chin level],[WARDROBE=cream linen],[CAMERA=85mm eye-level f/2.8].Negative:new face,beauty filter,extra fingers,neon,blue light."
MIRA×3:1 dawn market,oranges,rust coat,50mm.2 rainy tram,glance back,teal scarf,85mm.3 rooftop dusk,laughing,cream linen,35mm.
CHECK fail/reroll:scar/mole/eye-spacing moved;hairline/skin drift;key not upper-left,rim gone;neon/purple/pink creep;waxy skin,warped hands/eyes.Pass:Mira named in all 3.
NEW FACE:swap FACE block only;keep rest."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
