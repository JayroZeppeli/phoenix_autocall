"""Contrat d'interface partagé entre Alexis et Valérian.

NE PAS MODIFIER SANS ACCORD DES DEUX. Toute évolution se discute avant d'être codée.

Conventions globales :
- Taux, dividendes, volatilités : décimaux (0.03 = 3 %).
- Temps : années depuis la date de valorisation (ACT/365 implicite).
- Barrières : fractions du spot initial (0.8 = 80 %).
- Montants : multiples du nominal (notional = 1.0 par défaut).
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class HestonParams:
    """Paramètres d'un Heston mono-actif.

    Entrées :
        s0     : spot initial (> 0)
        v0     : variance initiale (> 0), PAS la volatilité
        kappa  : vitesse de retour à la moyenne (> 0)
        theta  : variance long terme (> 0)
        xi     : volatilité de la variance (> 0)
        rho    : corrélation spot / variance, dans [-1, 1]
        r      : taux sans risque continu
        q      : dividende continu
    """

    s0: float
    v0: float
    kappa: float
    theta: float
    xi: float
    rho: float
    r: float
    q: float = 0.0

    def validate(self) -> None:
        if self.s0 <= 0:
            raise ValueError("s0 doit être > 0")
        if min(self.v0, self.kappa, self.theta, self.xi) <= 0:
            raise ValueError("v0, kappa, theta, xi doivent être > 0")
        if not -1.0 <= self.rho <= 1.0:
            raise ValueError("rho doit être dans [-1, 1]")

    def feller_ok(self) -> bool:
        """Condition de Feller 2 kappa theta >= xi^2 (information, pas bloquant)."""
        return 2 * self.kappa * self.theta >= self.xi**2


@dataclass(frozen=True)
class PhoenixSpec:
    """Description d'un Phoenix Memory Autocall sur action unique.

    Chaque tuple a une entrée par date d'observation, dans l'ordre chronologique.
    La dernière date d'observation est la maturité.

    Entrées :
        obs_times        : dates de constatation, en années depuis la valorisation
        pay_times        : dates de paiement, même longueur que obs_times, pay >= obs
        coupon_rate      : coupon par période, en fraction du nominal (ex. 0.02)
        coupon_barrier   : barrière de coupon par date (step-down), fraction du spot initial
        autocall_barrier : barrière de rappel anticipé par date (step-down), fraction du spot initial
        ki_barrier       : barrière de protection, évaluée UNIQUEMENT à la maturité (européenne)
        notional         : nominal
        memory           : True = coupons manqués reportés, False = coupons perdus
    """

    obs_times: tuple[float, ...]
    pay_times: tuple[float, ...]
    coupon_rate: float
    coupon_barrier: tuple[float, ...]
    autocall_barrier: tuple[float, ...]
    ki_barrier: float
    notional: float = 1.0
    memory: bool = True

    @property
    def maturity(self) -> float:
        return self.obs_times[-1]

    def validate(self) -> None:
        n = len(self.obs_times)
        if n == 0:
            raise ValueError("obs_times ne peut pas être vide")
        for name in ("pay_times", "coupon_barrier", "autocall_barrier"):
            if len(getattr(self, name)) != n:
                raise ValueError(f"{name} doit avoir {n} entrées")
        if self.obs_times[0] <= 0:
            raise ValueError("la première date d'observation doit être > 0")
        if any(b <= a for a, b in zip(self.obs_times, self.obs_times[1:])):
            raise ValueError("obs_times doit être strictement croissant")
        if any(p < o for o, p in zip(self.obs_times, self.pay_times)):
            raise ValueError("chaque date de paiement doit être >= sa date d'observation")
        if not 0.0 < self.ki_barrier <= 1.0:
            raise ValueError("ki_barrier doit être dans (0, 1]")
        if min(self.coupon_barrier + self.autocall_barrier) <= 0:
            raise ValueError("les barrières doivent être > 0")


@dataclass(frozen=True)
class MCResult:
    """Résultat d'un pricing Monte Carlo.

    price     : moyenne des payoffs actualisés, en multiples du nominal
    stderr    : erreur standard de la moyenne
    payoffs   : payoff actualisé par trajectoire, shape (n_paths,)
    n_paths   : nombre de trajectoires utilisées
    """

    price: float
    stderr: float
    payoffs: np.ndarray
    n_paths: int

    @property
    def ci95(self) -> tuple[float, float]:
        return (self.price - 1.96 * self.stderr, self.price + 1.96 * self.stderr)
