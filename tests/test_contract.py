"""Tests du contrat d'interface. Doivent passer dès le jour 1, avant toute implémentation.

Lancer depuis la racine du projet : python -m pytest tests/
"""
import numpy as np
import pytest

from common.types import HestonParams, MCResult, PhoenixSpec


def base_params(**over) -> HestonParams:
    d = dict(s0=100.0, v0=0.04, kappa=2.0, theta=0.04, xi=0.5, rho=-0.7, r=0.02, q=0.0)
    d.update(over)
    return HestonParams(**d)


def base_spec(**over) -> PhoenixSpec:
    n = 4
    d = dict(
        obs_times=(0.25, 0.5, 0.75, 1.0),
        pay_times=(0.25, 0.5, 0.75, 1.0),
        coupon_rate=0.02,
        coupon_barrier=(0.8, 0.8, 0.75, 0.75),
        autocall_barrier=(1.0, 1.0, 0.95, 0.95),
        ki_barrier=0.6,
    )
    d.update(over)
    assert len(d["obs_times"]) == n
    return PhoenixSpec(**d)


def test_params_valid_passes():
    base_params().validate()


def test_params_rho_out_of_range_fails():
    with pytest.raises(ValueError):
        base_params(rho=1.5).validate()


def test_spec_valid_passes():
    base_spec().validate()


def test_spec_length_mismatch_fails():
    with pytest.raises(ValueError):
        base_spec(coupon_barrier=(0.8, 0.8)).validate()


def test_spec_pay_before_obs_fails():
    with pytest.raises(ValueError):
        base_spec(pay_times=(0.1, 0.5, 0.75, 1.0)).validate()


def test_mcresult_ci_is_symmetric():
    r = MCResult(price=1.0, stderr=0.01, payoffs=np.ones(10), n_paths=10)
    lo, hi = r.ci95
    assert pytest.approx(1.0 - lo) == hi - 1.0
