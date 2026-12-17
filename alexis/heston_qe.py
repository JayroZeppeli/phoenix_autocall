"""Heston mono-actif : fonction caractéristique, référence Fourier, simulation QE.

Responsable : Alexis
Dépend de : common/types.py
"""
from __future__ import annotations

import numpy as np

from common.types import HestonParams


def heston_char_fn(u: complex | np.ndarray, t: float, p: HestonParams) -> np.ndarray:
    """Fonction caractéristique de ln(S_t) sous Heston (formulation 'Little Heston Trap').

    Entrées :
        u : argument complexe (scalaire ou tableau)
        t : maturité en années (> 0)
        p : HestonParams

    Sortie :
        E[exp(i u ln S_t)] sous la mesure risque-neutre, même forme que u.
    """
    raise NotImplementedError("Alexis : à implémenter")


def price_vanilla_fourier(
    p: HestonParams,
    strike: float,
    t: float,
    is_call: bool = True,
) -> float:
    """Prix d'une option européenne vanille par intégration de Fourier.

    Sert de référence pour valider la simulation.

    Entrées :
        strike  : strike absolu (> 0)
        t       : maturité en années (> 0)
        is_call : True = call, False = put

    Sortie :
        prix en unités monétaires du spot (même unité que p.s0)
    """
    raise NotImplementedError("Alexis : à implémenter")


def simulate_heston_qe(
    p: HestonParams,
    times: np.ndarray,
    n_paths: int,
    seed: int,
    steps_per_year: int = 52,
    antithetic: bool = False,
) -> np.ndarray:
    """Simule le spot Heston par schéma QE (Andersen) pour la variance, log-Euler pour le spot.

    Entrées :
        times          : dates de sortie, croissantes, en années, times[0] > 0.
                         La grille interne ajoute des pas réguliers entre elles.
                         Les dates de times sont TOUJOURS présentes dans la sortie.
        n_paths        : nombre de trajectoires
        seed           : graine. Même graine + mêmes paramètres = mêmes trajectoires
                         (indispensable pour les différences finies des Grecs).
        steps_per_year : densité de la grille interne
        antithetic     : si True, la moitié des trajectoires utilise -Z (n_paths doit être pair).

    Sortie :
        spots, shape (n_paths, len(times)), spot simulé à chaque date de times.
    """
    raise NotImplementedError("Alexis : à implémenter")
