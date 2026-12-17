"""Moteur de pricing du Phoenix Memory Autocall (Monte Carlo).

Responsable : Alexis
Dépend de : common/types.py, alexis/heston_qe.py

Logique de payoff (à respecter exactement, Valérian la teste sur des trajectoires à la main) :
  À chaque date d'observation k, avec spot S_k :
    1. Si S_k >= autocall_barrier[k] : rappel. On verse nominal + coupon courant
       + mémoire (si memory=True). Le produit s'arrête.
    2. Sinon, si S_k >= coupon_barrier[k] : on verse coupon_rate * nominal,
       plus la mémoire accumulée si memory=True (la mémoire repart à zéro).
    3. Sinon : pas de coupon. Si memory=True, le coupon de la période est ajouté à la mémoire.
  À maturité, si le produit n'a pas été rappelé :
    - si S_T >= ki_barrier : remboursement du nominal (coupon de maturité inclus selon 2)
    - sinon : nominal * S_T / s0 (perte en capital proportionnelle)
  Chaque flux est actualisé à sa date de paiement pay_times[k] avec exp(-r * pay_times[k]).
"""
from __future__ import annotations

import numpy as np

from common.types import HestonParams, MCResult, PhoenixSpec


def phoenix_payoff_from_paths(
    spots_at_obs: np.ndarray,
    spec: PhoenixSpec,
    params: HestonParams,
) -> np.ndarray:
    """Payoff actualisé par trajectoire à partir des spots aux dates d'observation.

    C'est la fonction pure que Valérian teste sur des trajectoires construites à la main.

    Entrées :
        spots_at_obs : shape (n_paths, len(spec.obs_times)), spot à chaque date d'observation
        spec         : PhoenixSpec validé
        params       : HestonParams (utilisé pour r et s0)

    Sortie :
        payoffs, shape (n_paths,), en multiples du nominal, déjà actualisés.
    """
    raise NotImplementedError("Alexis : à implémenter")


def price_phoenix(
    params: HestonParams,
    spec: PhoenixSpec,
    n_paths: int = 100_000,
    seed: int = 0,
    steps_per_year: int = 52,
    antithetic: bool = False,
) -> MCResult:
    """Prix Monte Carlo du Phoenix sous Heston mono-actif, taux déterministes.

    Entrées :
        params         : HestonParams validé
        spec           : PhoenixSpec validé
        n_paths        : nombre de trajectoires
        seed           : graine (même graine = mêmes trajectoires)
        steps_per_year : densité de la grille de simulation
        antithetic     : variables antithétiques (n_paths doit être pair)

    Sortie :
        MCResult avec price, stderr, payoffs (shape (n_paths,)), n_paths.
    """
    raise NotImplementedError("Alexis : à implémenter")
