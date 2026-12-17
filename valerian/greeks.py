"""Grecs par différences finies avec nombres aléatoires communs.

Responsable : Valérian
Dépend de : common/types.py. Reçoit la fonction de pricing en argument (pas d'import d'Alexis),
ce qui permet de tester le cadre avec un moteur factice.

Règle : tous les prix bumpés utilisent la MÊME graine, sinon les différences finies sont bruitées.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Callable

from common.types import HestonParams, MCResult, PhoenixSpec

# Signature attendue pour la fonction de pricing injectée :
#   price_fn(params, spec, n_paths, seed) -> MCResult
PriceFn = Callable[[HestonParams, PhoenixSpec, int, int], MCResult]


@dataclass(frozen=True)
class GreekBumps:
    """Tailles des bumps.

    spot_rel : bump relatif du spot (0.01 = 1 %)
    vol_abs  : bump absolu de la volatilité instantanée sqrt(v0), en décimal (0.01 = 1 point)
    """

    spot_rel: float = 0.01
    vol_abs: float = 0.01


def bump_greeks(
    price_fn: PriceFn,
    params: HestonParams,
    spec: PhoenixSpec,
    n_paths: int = 100_000,
    seed: int = 0,
    bumps: GreekBumps = GreekBumps(),
) -> dict[str, float]:
    """Calcule delta, gamma, vega, vanna et volga par différences finies.

    Entrées :
        price_fn : fonction de pricing injectée (voir PriceFn)
        params   : HestonParams de base
        spec     : PhoenixSpec
        n_paths  : trajectoires par prix bumpé
        seed     : graine commune à tous les prix bumpés
        bumps    : tailles de bump

    Sortie :
        dict avec les clés 'price', 'delta', 'gamma', 'vega', 'vanna', 'volga'.
        delta et gamma sont en unités de prix par unité de spot.
        vega, vanna, volga sont par variation de sqrt(v0) (vol instantanée).
    """
    raise NotImplementedError("Valérian : à implémenter")


def bump_params_spot(params: HestonParams, rel: float) -> HestonParams:
    """Renvoie params avec s0 bumpé de rel (relatif). Utilitaire, déjà utilisable."""
    return replace(params, s0=params.s0 * (1.0 + rel))


def bump_params_vol(params: HestonParams, abs_vol: float) -> HestonParams:
    """Renvoie params avec sqrt(v0) bumpé de abs_vol (absolu). Utilitaire, déjà utilisable."""
    new_vol = max(params.v0**0.5 + abs_vol, 1e-6)
    return replace(params, v0=new_vol**2)
