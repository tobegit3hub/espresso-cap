# Espresso Cap

**58 mm portafilter / basket dust cap · designed for FDM 3D printing**

English | [中文](README-zh.md)

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

![Coffee Hat 58](images/cap_image.jpg)

> The photo shows a blue PLA print. The STL carries no color — off-white, black, or terracotta filament all work.

A low-profile basket lid: printed flat-top-down, no supports needed; it covers a 58 mm basket to keep dust out and lifts off with a finger tab. The top face holds an engraved line-art coffee cup icon, no text.
The `58` in the file name refers to the basket bore spec, not the cap's outer diameter — the cap is **69 mm** across and sits on the 70 mm basket lip.

---

## Design notes

- **69 mm body**: seats on the 70 mm basket lip with 0.5 mm clearance on the outside, so it doesn't rub against the portafilter's basket recess.
- **58.1 mm locating spigot × 2 mm deep**: drops into the basket mouth with 0.2–0.3 mm clearance per side, fitting common baskets with 58.5–58.7 mm bores; it never touches the puck.
- **Annular cavity**: hollow inside the spigot, giving the puck an extra 2 mm of headspace while cutting weight.
- **Integrated finger tab + Ø6 mm hanging hole**: no separate handle — hook a finger to lift it, or hang it on a hook.
- **0.5 × 45° top chamfer**: hides the first-layer elephant foot and leaves a clean highlight along the edge.
- **Coffee cup icon on top**: cup body, coffee surface, handle, saucer, and two wisps of steam form a line drawing, 1.1 mm deep; line width 1.5–2.2 mm, so it reads as a coffee mark without hurting the first layer.
- **One piece, no supports**: the part is a single closed solid; the print orientation is "top face down", so the first layer is the finished front face.

![Coffee cup icon on top](images/top.png)

---

## Key dimensions

| Item | Dimension |
|---|---|
| Body diameter | **Ø69.0 mm** |
| Body thickness | **2.4 mm** (0.5 × 45° top chamfer) |
| Locating spigot | **Ø58.1 mm × 2.0 mm deep** |
| Spigot wall / cavity | 2.0 mm / Ø54.1 mm |
| Fits basket bore | **58.5–58.7 mm** (0.20–0.30 mm per side) |
| Fits basket lip | **Ø70 mm** nominal |
| Seating contact ring | Ø60.1–69.0 mm (4.45 mm wide) |
| Finger tab | 18 mm wide, extends 11.5 mm, Ø6 mm hole |
| Overall footprint | **80.5 × 69.0 × 4.4 mm** |
| Top icon | Line-art coffee cup, approx. 34.2 × 26.2 mm, 1.1 mm deep |
| Solid volume / mass | 9.48 cm³ / 12.0 g (PETG, 100% infill) |
| Recommended print mass | approx. 8–9 g (3 walls, 15% infill) |

![Fit section](images/fit_section.png)

> The basket and coffee bed in the section drawing are illustrative, to show how the parts fit; the cap itself is drawn at true dimensions.

---

## Print recommendations

**Material**: PETG is first choice (moisture/temperature resistant, tough); PLA works fine too, but keep it out of the dishwasher or a hot car.

**Orientation**: use `coffee_hat_58mm_print.stl` / `.3mf` with the **top face (the icon side) down on the build plate**. Don't flip it and don't add supports.

**Settings (0.4 mm nozzle)**:

| Setting | Recommendation |
|---|---|
| Layer height | 0.16–0.20 mm |
| Walls | 3 |
| Top/bottom layers | 4–5 |
| Infill | 15% gyroid (or cubic) |
| Supports | **Off** |
| Brim | Optional; 3–5 mm brim helps large PETG flat faces stay flat |
| First layer | Normal squish, clean plate; if you get elephant foot, tune Z offset rather than sanding the top face |

- The 45° top chamfer, the small 45° chamfer inside the spigot, and the bridges under the icon lines all print; **no supports needed**.
- Some slicers (Bambu Studio / Orca) may flag "floating regions" around the hollow locating ring or the first-layer icon lines. The model is verified as a **single closed solid**; that warning is generic — just confirm in the slice preview that there are no floating islands.
- On the first layer the icon is a blind groove: 1.1 mm deep, widest line 2.2 mm, short bridges, printable on any normal FDM setup. If first-layer bridging struggles, drop `icon_depth` to 0.8 mm or layer height to 0.16 mm.

![Print orientation: top face down](images/print_orientation.png)

---

## Fit and fine-tuning

- This is a lid for **58 mm-class baskets**, not a cover for the whole portafilter; it covers the basket mouth and lip, not the handle.
- Lip outer/inner diameters vary 0.2–0.5 mm between basket brands. Measure before printing:
  - basket bore (the ring that holds coffee): should be **58.5–58.7 mm**;
  - basket lip outer diameter: around **70 mm**.
- **Too tight**: lightly sand the outside of the spigot with 400-grit paper, test as you go; don't sand the top face or the icon gets shallower.
- **Too loose**: wrap the spigot with one layer of 0.1 mm high-temperature tape, or change `plug_dia` from 58.1 to 58.3 in the source and re-export.
- The cap just sits under gravity, it doesn't lock; lift it by the tab, not by prying the icon.
- The tab sticks out 11.5 mm; if it lands on a portafilter ear or the lever, rotate the cap so the tab clears them. It is not a seal — it keeps dust out but not odors.

---

## Files

| File | Purpose |
|---|---|
| `coffee_hat_58mm_print.stl` | **Recommended print file**, pre-posed "top face down" |
| `coffee_hat_58mm_print.3mf` | Same as above, 3MF, units mm, single object |
| `coffee_hat_58mm.stl` | Display/assembly pose (top face up, spigot down) |
| `coffee_hat_58mm.glb` | Preview model with normals |
| `coffee_hat_58mm.py` | Parametric source (dimensions, icon scale/depth) |
| `make_diagrams.py` | Generates the fit-section diagram |
| `coffee_hat_58mm_report.txt` | Geometry and print check report |
| `coffee_hat_58mm_spec.json` | Parameters and statistics |
| `images/` | Published images used in this README |
| `renders/` | Render pipeline (`scene.html`) and local render output, gitignored |

> For printing, use the files ending in `_print`. `coffee_hat_58mm.stl` is the "in-use" pose; rotate it 180° around X in the slicer before printing.

---

## Regenerating

```bash
python3 -m pip install trimesh shapely manifold3d mapbox_earcut matplotlib
python3 coffee_hat_58mm.py --outdir .
python3 make_diagrams.py
```

The commonly tweaked parameters live in `Params` at the top of `coffee_hat_58mm.py`:

- `plug_dia`: spigot outer diameter, default 58.1;
- `flange_dia`: body outer diameter, default 69.0;
- `plate_thickness`: body thickness, default 2.4;
- `icon_scale`: coffee cup icon scale, default 1.0 (approx. 34.2 × 26.2 mm);
- `icon_depth`: icon engraving depth, default 1.1 mm.

Renders are produced by `renders/scene.html` (three.js); they only affect presentation, not the model.

---

## Validation

- Mesh: **44,160 triangles, single connected component, watertight**;
- Solid volume 9.48 cm³; 12.0 g at 100% infill in PETG;
- Sliced in Bambu Studio / X1C / 0.20 mm standard profile: **22 layers, approx. 15 min, 7.09 cm³ of filament, no supports**;
- No overhangs steeper than 45°; only the 45° top chamfer, the small 45° spigot chamfer, and the 1.1 mm icon-line bridges;
- The first-layer contact surface is the final visible top face, so the top carries the build plate texture (fine matte on PEI, glossy on smooth plates).

---

## Use and safety

- This is a **dust cap**, not a basket filter or puck screen — don't put it in the extraction path.
- FDM layer lines trap dust and coffee grounds; hand-wash regularly with warm water and mild detergent, and dry fully before use. No dishwasher (PLA deforms, and PETG can too at high heat).
- Not certified for food contact; don't leave it in prolonged contact with oils or acidic foods.
- Clean the icon groove with a soft brush; don't scrape it with sharp tools.

---

*Working name: Coffee Hat 58. Not an official accessory of any espresso machine or portafilter brand; dimensions are designed around common 58 mm baskets — check yours before printing.*

---

## License

Apache License 2.0 — see [LICENSE](LICENSE). You may use, modify, print and redistribute this design and its files, including commercially, as long as you keep the copyright notice and the license text, and state any changes you made.

Copyright 2026 tobe.
