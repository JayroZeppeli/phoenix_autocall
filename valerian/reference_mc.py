"""Référence indépendante du Phoenix : schéma différent de celui d'Alexis.

Responsable : Valérian
Dépend de : common/types.py UNIQUEMENT.

IMPORTANT : ce module ne doit PAS importer alexis/. L'indépendance est le but.
Schéma : Euler log-spot avec full truncation pour la variance (pas de QE).
Les deux implémentations doivent concorder à l'intervalle de confiance près.
"""
from __future__ import annotations

import numpy as np

from common.types import HestonParams, MCResult, PhoenixSpec


def price_phoenix_reference(
    params: HestonParams,
    spec: PhoenixSpec,
    n_paths: int = 200_000,
    seed: int = 1,
    steps_per_year: int = 252,
) -> MCResult:
    """Prix de référence du Phoenix, schéma Euler full truncation.

    Entrées :
        params         : HestonParams validé
        spec           : PhoenixSpec validé
        n_paths        : nombre de trajectoires
        seed           : graine (différente de celle d'Alexis par défaut)
        steps_per_year : pas plus fin que celui d'Alexis, pour limiter le biais de discrétisation

    Sortie :
        MCResult avec price, stderr, payoffs (shape (n_paths,)), n_paths.
        Le payoff applique la même logique que alexis/engine.py (voir sa docstring).
    """
    raise NotImplementedError("Valérian : à implémenter")
