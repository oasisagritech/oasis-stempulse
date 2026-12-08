"""Checks on the StemPulse simulation."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stem_mc  # noqa: E402
from stempulse import core  # noqa: E402

S = stem_mc.SETTINGS
RUNS = 30


def run(name):
    return stem_mc.evaluate(S[name], RUNS, 5)


def test_shielded_differential_probe_tracks_daily_totals():
    assert run("differential thermocouple, shielded, no night flow")["daily_total_mean_abs_error_pct"] < 8


def test_separate_amplifier_chips_add_error():
    ideal = run("differential thermocouple, shielded, no night flow")
    chips = run("two separate thermocouple chips (0.25 degC steps, +-1 degC offset)")
    assert chips["daily_total_mean_abs_error_pct"] > 1.5 * ideal["daily_total_mean_abs_error_pct"]


def test_sun_on_the_probes_biases_the_day():
    assert run("no radiation shield (1 degC gradient swing)")["daily_total_mean_abs_error_pct"] > 20


def test_night_flow_makes_each_night_dt_max_underestimate_flow():
    nightly = run("night flow 0-15% of peak, dT_max from each night")
    weekly = run("night flow 0-15% of peak, dT_max = 7-day max")
    assert nightly["daily_total_bias_pct"] < -20
    assert weekly["daily_total_mean_abs_error_pct"] < nightly["daily_total_mean_abs_error_pct"]
    assert nightly["early_morning_readings_reported_as_zero"] > weekly["early_morning_readings_reported_as_zero"]


def test_uses_the_kits_own_constants():
    assert (core.GRANIER_A, core.GRANIER_B) == (119e-6, 1.231)
