# Build and verify the 51-star flag

[Project overview](../README.md) · [Geometry](../docs/geometry.en.md) · [Source dimensions](geometry.py)

Run the following commands from the repository root with Python 3.9 or later. The SVG, EPS, DXF, JSON, and CSV generators use the standard library. The scripts calculate the geometry directly.

```sh
python3 tools/build.py
python3 tools/plates.py
python3 tools/verify.py
```

## Rebuild the PDFs

Both PDFs are included in the repository. To rebuild them, install ReportLab in a virtual environment. The construction sheets use standard PDF fonts. No separate font download is needed.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements.txt
.venv/bin/python tools/build.py --pdf
.venv/bin/python tools/plates.py --pdf
.venv/bin/python tools/verify.py
```

## Using the files

- Each star in the [main SVG](../artwork/flag.svg) is a separate polygon. The [layered SVG](../artwork/flag-layered.svg) has five Inkscape layers, one each for the stripes and canton and one for each group of 17 stars. The [compact SVG](../artwork/flag-compact.svg) reuses one star definition.
- Place the [transparent star overlay](../artwork/stars.svg) on a colored background to see the white stars.
- Import the [DXF](../artwork/canton-mm.dxf) in millimeters. Hide the `FRAME_MM` layer to isolate the stars.
- The [construction sheets](../drawings/construction.en.pdf) give all dimensions as proportions. The diagrams use different scales, so follow the labels when drawing a flag of your own.
- The [verification script](verify.py) checks the proportions, 51 centers, both axes of symmetry, 510 vertices, drawing grid, and local documentation links.
