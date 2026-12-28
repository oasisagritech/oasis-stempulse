# StemPulse

**Concept (TRL 2)** · Granier calculation and CSV export: software checked on synthetic data only ([checks and limits](SOFTWARE-EVIDENCE.md)). No physical build, real data or field trial yet.

StemPulse estimates how fast water moves up a plant stem or tree trunk, using two needle probes (one heated, one not) and the Granier thermal dissipation method. The idea is to see plant water use directly instead of guessing from the weather.

**Stage: concept. No physical build, no real data, no field trial yet.** All numbers in the tests are made up to check the arithmetic. Part prices are given where a source was found; the needle probes, heater wire, heater supply and radiation shield still need a quote. The OpenSCAD file has been rendered but not sliced or printed.

## Contents
- `src/stempulse/core.py` - the calculation
- `src/stempulse/export.py` - writes the shared Oasis export format (checked by [oasis-discovery](https://github.com/oasisagritech/oasis-discovery))
- `bom/parts_list.csv` - parts, with prices where a source was found
- `hardware/openscad/probe_guide.scad` - editable mount, CAD rendered only
- `hardware/wiring.md` - how the parts connect
- `docs/FIELD_PROTOCOL.md` - how to run a first honest test
- `tests/` - `pytest -q`
- `sim/` - virtual build: simulated sap flow through the Granier calculation, with findings (`sim/README.md`)

## Known limits
- The Granier constants (119e-6 and 1.231) come from the original calibration on woody species. For other species or stems they may be off by a large factor and need a species-specific calibration; treat the output as a relative index until you have one.
- Design heater power is set to 0.2 W per heated probe in `core.py` as a single named constant. Confirm it against the probe you actually build.
- `dT_max` (the temperature difference at zero flow) must be taken from your own night-time records and drifts with weather.

Author: Hicham Haddad (ORCID 0009-0006-3958-1190), Oasis Agritech. Works offline; no cloud service.

## Cite
Haddad H. (2026). StemPulse v0.2.0 [Software]. Oasis Agritech. https://doi.org/10.5281/zenodo.24876744

## Use of AI

Much of this repository (code, designs and documentation) was produced with generative AI tools, including Anthropic's Claude, OpenAI Codex and Google Gemini, under the direction of the author. Check anything here before you rely on it. See [AI-USE.md](.github/AI-USE.md) and [how generative AI was used](https://oasisagritech.org/pricing/#ai).

[`okh.toml`](okh.toml) lists where the parts list, build instructions and design files are, in the machine-readable Open Know-How format, so that open hardware search engines and reviewers (for example under DIN SPEC 3105) can find them.

## License

- Software: MIT, see [LICENSE](LICENSE).
- Hardware design (the CAD in [hardware/](hardware/) and the parts list in [bom/](bom/)): CERN Open Hardware Licence Version 2, Permissive (CERN-OHL-P-2.0), see [LICENSE-HARDWARE.txt](LICENSE-HARDWARE.txt).
- Documentation (this README and the other written guides, protocols and data sheets): Creative Commons Attribution 4.0 (CC BY 4.0), see [LICENSE-DOCS.txt](LICENSE-DOCS.txt).

The [`LICENSES/`](LICENSES/) folder and [`REUSE.toml`](REUSE.toml) record which licence covers each file, in the machine-readable [REUSE](https://reuse.software/) format. Security problems: see [SECURITY.md](.github/SECURITY.md). Contributions: see [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## 3D-printable parts

OpenSCAD source and STL files are in [`hardware/openscad/`](hardware/openscad/). [Turn them in 3D](https://oasisagritech.org/designs/stempulse/). CAD only: not yet sliced, printed or fit-checked.
