# StemPulse virtual build

StemPulse has no device code yet, so the virtual build tests the part that exists: the Granier
calculation in `src/stempulse/core.py` and the field protocol's way of finding `dT_max`. A simulated
stem has sap flow from 07:00 to 19:00, peaking early afternoon, with sunny and cloudy days. Its true
probe temperature difference follows the Granier relation. A modelled probe pair reads it every 10
minutes for 14 days; `dT_max` is taken from each night (00:00–06:00) as the protocol says, and every
reading goes through the kit's own `sap_flux_density`. The daily total is compared with the truth.

Truth and estimate use the same Granier constants, so this checks the measurement only. The
species calibration, which the main README already flags, can add a much larger error on top.

Nothing here is measured. It shows where the design is weak before parts are bought.

    python -m pytest -q          # includes sim/test_stem_mc.py
    python sim/stem_mc.py        # a few seconds

## What it found (2026-12-08)

Daily total sap flux, 200 simulated 14-day records per setting:

| Setting | Bias | Mean error | 1 day in 10 off by more than | 07:30–09:00 flow read as zero |
| --- | --- | --- | --- | --- |
| Differential thermocouple on a fine ADC, shielded | −4% | 4% | 7% | 0% |
| Two separate thermocouple chips (0.25 °C steps, ±1 °C offset each) | −2% | 10% | 20% | 0% |
| No radiation shield (1 °C daily gradient between the probes) | **−35%** | 35% | 57% | 1% |
| Night-time flow 0–15% of peak, `dT_max` from each night | **−38%** | 38% | 57% | **17%** |
| Same, `dT_max` = highest night of the last 7 | −13% | 18% | 36% | 3% |

1. **Night-time flow breaks "dT_max from each night's maximum".** In dry, windy oasis nights, and
   while stems refill after a hot day, water keeps moving at night. The night's maximum is then
   below the true zero-flow value, so the whole next day reads low (by 38% on average here) and
   early-morning flow is clamped to zero. Taking the highest night of the last seven cut the error
   by half. Better still, note humid, still nights in the log and take `dT_max` from those. Step 3
   of the field protocol asks for the night-to-night change; a night that is clearly lower than its
   neighbours is the sign.
2. **Shield the stem.** Sun warming one probe more than the other adds a gradient that the method
   reads as flow; a 1 °C daily swing moved daily totals by about a third. The insulation wrap in the
   BOM is not optional. To measure what is left, switch the heater off for a few hours on one day
   and log the difference: that is the natural gradient.
3. **Measure the difference directly.** Two separate thermocouple-amplifier chips each bring their
   own offset and coarse 0.25 °C steps, which more than doubled the error. Wire the two thermocouples
   in series opposition (a differential thermocouple) into one fine ADC, as the BOM's 0.05 °C target
   implies.

## Assumptions

| Item | Value | Basis |
| --- | --- | --- |
| Flow | 07:00–19:00, peak K 0.3–1.2 per day | assumed |
| Zero-flow dT | 9–11 °C, drifting ±0.3 °C over the fortnight | typical for 0.2 W Granier probes; assumed |
| Night flow | 0–15% of the day's peak on each night (when enabled) | assumed for dry, windy nights |
| Natural gradient | daily swing ±0.1 °C shielded, ±1 °C unshielded | assumed |
| Differential probe | 0.01 °C steps, 0.01 °C noise | assumed |
| Separate chips | 0.25 °C steps, ±1 °C fixed offset | 0.25 °C is typical of cheap thermocouple amplifier chips; offset assumed |
