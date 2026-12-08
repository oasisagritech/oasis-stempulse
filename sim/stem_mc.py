"""Virtual build of StemPulse: simulated sap flow in a stem read by a modelled heated and reference
probe pair, run through the kit's own Granier calculation (src/stempulse/core.py).

    python sim/stem_mc.py               # 200 simulated 14-day records per setting, seconds
    python sim/stem_mc.py --runs 1000

Truth and measurement use the same Granier constants, so this tests the measurement and the
choice of dT_max only, not the species calibration (which the README already flags). Plant
behaviour and sensor errors are assumptions (see sim/README.md); nothing here is measured.
"""
import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from stempulse import core  # noqa: E402

STEP_MIN, DAYS = 10, 14
SPD = 24 * 60 // STEP_MIN
N = DAYS * SPD


@dataclass(frozen=True)
class Probe:
    resolution_c: float = 0.01         # differential thermocouple on a microvolt ADC
    offset_u: float = 0.0              # fixed offset in dT (uniform ±), e.g. two separate amplifier chips
    ntg_amp_c: float = 0.1             # natural thermal gradient between the probes (daily swing), shielded
    night_flow: tuple = (0.0, 0.0)     # night-time flow as a share of the day's peak (dry, windy nights)
    dtmax_method: str = "each night"   # or "7-day max"


SETTINGS = {
    "differential thermocouple, shielded, no night flow": Probe(),
    "two separate thermocouple chips (0.25 degC steps, +-1 degC offset)": Probe(resolution_c=0.25, offset_u=1.0),
    "no radiation shield (1 degC gradient swing)": Probe(ntg_amp_c=1.0),
    "night flow 0-15% of peak, dT_max from each night": Probe(night_flow=(0.0, 0.15)),
    "night flow 0-15% of peak, dT_max = 7-day max": Probe(night_flow=(0.0, 0.15), dtmax_method="7-day max"),
}


def plant(rng, p: Probe):
    """True dT and true sap flux density for one 14-day record."""
    t_h = np.arange(N) * STEP_MIN / 60
    hour = t_h % 24
    day = (t_h // 24).astype(int)
    k_peak = rng.uniform(0.3, 1.2, DAYS)[day]                  # sunny and cloudy days differ
    shape = np.clip(np.sin((hour - 7) / 12 * np.pi), 0, None) ** 1.5   # flow 07:00-19:00, peak ~13:00
    night = rng.uniform(*p.night_flow, DAYS)[day] if p.night_flow[1] else np.zeros(N)
    flux_peak = core.GRANIER_A * k_peak ** core.GRANIER_B
    flux = flux_peak * np.maximum(shape, night * (shape == 0))
    k = (flux / core.GRANIER_A) ** (1 / core.GRANIER_B)
    dtmax = rng.uniform(9, 11) + 0.3 * np.sin(t_h / (DAYS * 24) * 2 * np.pi * rng.uniform(0.5, 1.5))
    dt = dtmax / (1 + k)
    return t_h, hour, day, dt, flux


def measure(rng, p: Probe, hour, dt):
    ntg = p.ntg_amp_c * np.sin((hour - 10) / 24 * 2 * np.pi + rng.uniform(-0.5, 0.5))
    m = dt + ntg + rng.uniform(-p.offset_u, p.offset_u) + rng.normal(0, 0.01, len(dt))
    return np.round(m / p.resolution_c) * p.resolution_c


def dtmax_series(p: Probe, hour, day, m):
    """dT_max for each step, from the night before (00:00-06:00), as the field protocol says."""
    nightly = np.array([m[(day == d) & (hour < 6)].max() for d in range(DAYS)])
    if p.dtmax_method == "7-day max":
        nightly = np.array([nightly[max(0, d - 6):d + 1].max() for d in range(DAYS)])
    return nightly[day]


def evaluate(p: Probe, runs: int, seed: int) -> dict:
    plant_rng, rng = np.random.default_rng(seed), np.random.default_rng(seed + 1)
    daily_err, low_flow_zero = [], []
    for _ in range(runs):
        t_h, hour, day, dt, flux = plant(plant_rng, p)
        m = measure(rng, p, hour, dt)
        dmax = dtmax_series(p, hour, day, m)
        est = np.array([core.sap_flux_density(max(a, 1e-3), b) for a, b in zip(m, dmax)])
        for d in range(1, DAYS):                              # day 0 has no night before it
            idx = day == d
            daily_err.append(est[idx].sum() / flux[idx].sum() - 1)
        morning = (hour >= 7.5) & (hour < 9) & (day > 0)      # low but real flow
        low_flow_zero.append(np.mean(est[morning] == 0))
    e = np.array(daily_err) * 100
    return {"daily_total_bias_pct": float(e.mean()), "daily_total_mean_abs_error_pct": float(np.abs(e).mean()),
            "daily_total_p90_abs_error_pct": float(np.quantile(np.abs(e), 0.9)),
            "early_morning_readings_reported_as_zero": float(np.mean(low_flow_zero))}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--runs", type=int, default=200)
    parser.add_argument("--seed", type=int, default=20261208)
    parser.add_argument("--output", type=Path, default=HERE / "results" / "stem_mc.json")
    args = parser.parse_args(argv)
    report = {"note": "Predicted from assumed plant behaviour and sensor errors; not measured.",
              "runs": args.runs, "seed": args.seed, "settings": {}}
    print("Daily total sap flux, estimate versus truth (same Granier constants for both)")
    for name, p in SETTINGS.items():
        r = evaluate(p, args.runs, args.seed)
        report["settings"][name] = {"probe": asdict(p), **r}
        print(f"  {name:66s} bias {r['daily_total_bias_pct']:+6.1f}%   mean |err| {r['daily_total_mean_abs_error_pct']:5.1f}%"
              f"   p90 {r['daily_total_p90_abs_error_pct']:5.1f}%   07:30-09:00 read as zero {r['early_morning_readings_reported_as_zero']:4.0%}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nwrote {args.output}")
    return report


if __name__ == "__main__":
    main()
