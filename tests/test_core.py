import pytest
from stempulse.core import k_index, sap_flux_density


def test_no_flow_gives_zero():
    assert k_index(8.0, 8.0) == 0.0 and sap_flux_density(8.0, 8.0) == 0.0


def test_known_value():
    # dT_max 10, dT 5 -> K = 1 -> Fd = 119e-6
    assert sap_flux_density(5.0, 10.0) == pytest.approx(119e-6)


def test_more_flow_gives_more_flux():
    assert sap_flux_density(4.0, 10.0) > sap_flux_density(6.0, 10.0)


def test_bad_input():
    with pytest.raises(ValueError):
        k_index(0, 10)
