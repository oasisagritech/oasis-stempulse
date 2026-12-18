# StemPulse: 3D-printable parts

Drilling guide that keeps two needle probes parallel.

**Status:** CAD available: drafted in OpenSCAD and rendered to STL. Not sliced, printed or fit-checked.

Source: `probe_guide.scad` (OpenSCAD 2021.01 or later). Board and sensor sizes are nominal: measure yours and edit the source before printing.

| File | Size X × Y × Z (mm) | Solid volume, before (cm³) | Revision 3 (cm³) | Saved |
|---|---|---|---|---|
| `stl/probe_guide.stl` | 20 × 116 × 15 | 34.7 | 19.0 | 45% |

**Revision 3 (2026-12-18):** instead of a solid block, two full-height bosses with rounded corners hold the needle bores, joined by a T-section bar (20 × 3 mm base, 5 mm web, 3 mm fillets), with a 0.6 mm bed chamfer. Both 15 mm needle bores, the 100 mm spacing and the flat faces of the bosses on both sides are unchanged (checked by `parts_check.json` with `tools/parts_check/parts_check.py` from the website repo). Volumes are solid volumes; actual filament depends on infill.

3D view: https://oasisagritech.org/designs/stempulse/

Licence: CERN-OHL-P-2.0 (hardware).
