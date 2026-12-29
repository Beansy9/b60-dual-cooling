# Rebuilding R7

The printable files are ready for slicing. Source rebuilding is optional. The printed parts, support hardware and adjustments are documented in [Assembly](Assembly.md).

The baseline includes triangulated inputs in src/base. B10 and B11 are the pre-revision duct bodies. R5 inputs 12–17 are rail, bar and leg pairs, 18 is the spacer and 20 is the open insert. Each NPZ stores millimetre vertices v and triangle indices f. These are mesh inputs without original modelling history. The R7 integral port operations are in src/ducts.py. The retainer, gauge, TPU grommets and gaskets are generated in src/seals.py. The plate list and transforms live in src/plates.py.

## Reproduction

Use a clean checkout. Rebuilding overwrites generated print files. The tested environment used Python 3.12, Blender 4.3.2 on PATH and the packages in requirements.txt. Run these commands from the project root with an activated virtual environment.

```sh
python -m pip install -r requirements.txt
python src/rebuild.py
python tests/check_release.py
```

The last command can also check the existing release without third-party packages. To regenerate the A4 templates after a full rebuild, run `python src/templates.py` on Linux with DejaVu Sans installed at the paths in that file. The PNG illustrations are static, so update them separately after changing the design.

## Verification scope

- Both 3MFs read back through lib3mf with zero warnings. Mesh components were checked for nonzero volume, paired directed edges, connectivity and valid orientation. The release test checks plate membership, units, STL binary length and the presence of the PDF.
- Blender screens the duct meshes for mutual intersections at 80, 81.28 and 86 mm centre spacing. These are discrete tests. Fan hole centres are checked at 105 mm square.
- A 16 × 21 × 24 mm rectangular surrogate and a conservative 32 mm square turning envelope screen the disconnected plug path. Static clearances use a 0.05 mm numerical separation at the grommet face to exclude shared triangles. No wire stiffness, snap force, manufacturing tolerances or thermals are simulated.
- The print projects are geometry-only 3MFs. No machine G-code or printer calibration is supplied. Review the slices in Bambu Studio before printing.
