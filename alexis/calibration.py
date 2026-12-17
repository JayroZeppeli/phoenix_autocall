"""Calibration de Heston mono-actif sur une surface de volatilité implicite.

Responsable : Alexis
Dépend de : common/types.py, alexis/heston_qe.py
"""
from __future__ import annotations

from dataclasses import dataclass, field

from common.types import HestonParams


@dataclass(frozen=True)
class VolQuote:
    """Un point de la surface de volatilité implicite.

    Entrées :
        t       : maturité en années (> 0)
        strike  : strike absolu (> 0)
        iv      : volatilité implicite, décimal (0.22 = 22 %)
        weight  : poids dans la fonction de perte (1.0 par défaut)
    """

    t: float
    strike: float
    iv: float
    weight: float = 1.0


@dataclass
class CalibrationReport:
    """Diagnostic de calibration.

    params        : paramètres calibrés
    rmse_iv       : erreur quadratique moyenne sur les volatilités implicites
    residuals     : erreur (iv modèle - iv marché) par quote, même ordre que les quotes
    converged     : indicateur de convergence de l'optimiseur
    fixed        : noms des paramètres maintenus fixes (ex. ['rho'])
    """

    params: HestonParams
    rmse_iv: float
    residuals: list[float] = field(default_factory=list)
    converged: bool = False
    fixed: list[str] = field(default_factory=list)


def calibrate_heston(
    s0: float,
    r: float,
    q: float,
    quotes: list[VolQuote],
    initial: HestonParams | None = None,
    fixed: tuple[str, ...] = (),
) -> CalibrationReport:
    """Calibre (v0, kappa, theta, xi, rho) sur les quotes, par moindres carrés pondérés.

    Entrées :
        s0     : spot initial
        r, q   : taux et dividende continus
        quotes : liste de VolQuote (au moins 5 points recommandés)
        initial: point de départ. Si None, une valeur raisonnable est choisie.
        fixed  : noms de paramètres à ne pas calibrer, ex. ('rho', 'xi') si mal identifiés.

    Sortie :
        CalibrationReport
    """
    raise NotImplementedError("Alexis : à implémenter")
