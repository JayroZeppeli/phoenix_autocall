"""Réduction de variance : variables de contrôle et combinaison antithétique.

Responsable : Valérian
Dépend de : common/types.py. Ne dépend d'aucune implémentation de pricing.
"""
from __future__ import annotations

import numpy as np

from common.types import MCResult


def control_variate(
    payoffs: np.ndarray,
    control_payoffs: np.ndarray,
    control_expectation: float,
) -> MCResult:
    """Estimateur à variable de contrôle.

    Estime E[payoffs] en corrigeant par la variable de contrôle dont l'espérance est connue
    (par exemple le prix Black-Scholes d'une vanille, actualisé et calculé sur les mêmes trajectoires).

    Entrées :
        payoffs             : payoffs actualisés du produit, shape (n_paths,)
        control_payoffs     : payoffs actualisés de la variable de contrôle, MÊMES trajectoires,
                              shape (n_paths,)
        control_expectation : espérance exacte de la variable de contrôle

    Sortie :
        MCResult. Le champ payoffs contient les payoffs corrigés, price et stderr sont ceux
        de l'estimateur corrigé.
    """
    raise NotImplementedError("Valérian : à implémenter")


def antithetic_combine(payoffs_plus: np.ndarray, payoffs_minus: np.ndarray) -> MCResult:
    """Combine les payoffs issus de Z et de -Z en une moyenne par paire.

    Entrées :
        payoffs_plus  : payoffs pour les trajectoires avec Z, shape (m,)
        payoffs_minus : payoffs pour les trajectoires avec -Z, shape (m,)

    Sortie :
        MCResult avec m paires. Le stderr tient compte de la corrélation intra-paire.
    """
    raise NotImplementedError("Valérian : à implémenter")
