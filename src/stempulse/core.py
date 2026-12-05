"""Granier thermal dissipation calculation.

K = (dT_max - dT) / dT
sap flux density Fd = 119e-6 * K ** 1.231   (m3 per m2 per s, original Granier 1985 constants)
These constants were calibrated on woody species; calibrate for yours before trusting absolute values.
"""

HEATER_POWER_W = 0.2  # design value per heated probe; confirm against your build
GRANIER_A = 119e-6
GRANIER_B = 1.231


def k_index(dT, dT_max):
    if dT <= 0 or dT_max <= 0:
        raise ValueError("temperature differences must be positive")
    if dT > dT_max:
        return 0.0  # no flow (or noise): clamp rather than return a negative flux
    return (dT_max - dT) / dT


def sap_flux_density(dT, dT_max, a=GRANIER_A, b=GRANIER_B):
    return a * k_index(dT, dT_max) ** b
