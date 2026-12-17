"""Impact des paramètres de conception sur le coupon équitable.

Responsable : Valérian
Dépend de : common/types.py, valerian/greeks.py (PriceFn)

Coupon équitable : coupon_rate tel que le prix du produit égale le nominal.
"""
from __future__ import annotations

from dataclasses import replace

from common.types import HestonParams, PhoenixSpec
from valerian.greeks import PriceFn


def fair_coupon(
    price_fn: PriceFn,
    params: HestonParams,
    spec: PhoenixSpec,
    n_paths: int = 100_000,
    seed: int = 0,
    lo: float = 0.0,
    hi: float = 0.10,
    tol: float = 1e-4,
    max_iter: int = 40,
) -> float:
    """Coupon par période qui rend le prix égal au nominal, par recherche de racine.

    Entrées :
        price_fn : fonction de pricing injectée
        params   : HestonParams
        spec     : PhoenixSpec ; son coupon_rate est ignoré et remplacé pendant la recherche
        lo, hi   : bornes de recherche du coupon (fractions du nominal)
        tol      : tolérance sur le prix, en multiples du nominal

    Sortie :
        coupon_rate équitable (float)
    """
    raise NotImplementedError("Valérian : à implémenter")


def sweep_design(
    price_fn: PriceFn,
    params: HestonParams,
    spec: PhoenixSpec,
    param_name: str,
    values: list,
    n_paths: int = 100_000,
    seed: int = 0,
) -> list[dict]:
    """Coupon équitable pour chaque valeur d'un paramètre de conception.

    Entrées :
        param_name : nom d'un champ de PhoenixSpec, ex. 'autocall_barrier' ou 'obs_times'.
                     Pour les champs tuples (barrières step-down), passer une liste de tuples.
        values     : valeurs à balayer
        n_paths, seed : paramètres de pricing communs à tous les points

    Sortie :
        liste de dict {'value': ..., 'fair_coupon': float}, dans l'ordre de values.
    """
    raise NotImplementedError("Valérian : à implémenter")


def with_spec_field(spec: PhoenixSpec, name: str, value) -> PhoenixSpec:
    """Renvoie une copie de spec avec un champ remplacé. Utilitaire, déjà utilisable."""
    return replace(spec, **{name: value})
