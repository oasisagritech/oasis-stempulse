# StemPulse · software checks

15 December 2026 · Stage: Concept (TRL 2). These are software checks on synthetic data, not a hardware or field result.

**Tested function** — Granier calculation and CSV export. All inputs are synthetic.

## Result

10 automated tests passed. A simulated 10 °C difference at the 10 °C baseline gave zero flux. A 5 °C difference gave index 1 and the model coefficient. The existing model also ran 50 repeats per setting with seed 20261215.

## Repeat the run

Run from this project directory using Python 3.13 and pytest. Use NumPy for sensor models and signal simulations, Pillow for AquaGreen, Node.js for browser parity and Drumline, and a C++17 compiler for firmware replay. The combined package includes the tested versions.

```
python -m pytest -q
python sim/replay_export.py synthetic-export.csv
python sim/stem_mc.py --runs 50 --seed 20261215 --output model.json
```

## Evidence still needed

Test zero flow and compare the index against water loss by weighing.

Base revision before this release: [cfcb107cf5](https://github.com/oasisagritech/oasis-stempulse/commit/cfcb107cf50bfcf4a05f5d537d0991a2b4ece481). See [test log](software-evidence/run.txt).
