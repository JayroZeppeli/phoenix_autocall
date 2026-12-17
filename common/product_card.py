"""Fiche produit figée et paramètres de travail.

Responsable : commun (validé par Alexis et Valérian)
Ce fichier ne contient AUCUNE donnée de marché réelle. Les valeurs de MARKET et HESTON
sont des valeurs de travail, à remplacer par les données du jour (source et date à noter).

Choix et justifications : voir common/product_card.md
"""
from __future__ import annotations

from common.types import HestonParams, PhoenixSpec

VALUATION_DATE = "2026-12-17"

# ---------------------------------------------------------------------------
# Produit : Phoenix Memory Autocall, action unique, 5 ans, observations trimestrielles
# ---------------------------------------------------------------------------

N_OBS = 20                                   # 5 ans x 4 trimestres
OBS_TIMES = tuple(round(0.25 * k, 2) for k in range(1, N_OBS + 1))

NON_CALL = 1000.0                            # barrière impossible à atteindre (pas de rappel)


def _by_year(values_per_year: list[float]) -> tuple[float, ...]:
    """Une valeur par année, répétée sur les 4 trimestres de cette année."""
    out = []
    for v in values_per_year:
        out.extend([v] * 4)
    return tuple(out)


# Barrière de coupon step-down : 80 % années 1-2, 75 % années 3-4, 70 % année 5
COUPON_BARRIER = _by_year([0.80, 0.80, 0.75, 0.75, 0.70])

# Barrière de rappel step-down, avec non-call la première année
# année 1 : non-call ; années 2 à 5 : 100 %, 95 %, 90 %, 85 %
AUTOCALL_BARRIER = tuple([NON_CALL] * 4 + list(_by_year([1.00, 0.95, 0.90, 0.85])))

# Barrière de protection, européenne, évaluée à maturité
KI_BARRIER = 0.60

# Coupon : valeur provisoire, remplacée par le coupon équitable calculé (valerian/sensitivities.py)
COUPON_RATE_PROVISIONAL = 0.02

NOTIONAL = 1.0
MEMORY = True


def default_spec(coupon_rate: float = COUPON_RATE_PROVISIONAL) -> PhoenixSpec:
    """Fiche produit par défaut : paiement le jour de l'observation, mémoire activée."""
    spec = PhoenixSpec(
        obs_times=OBS_TIMES,
        pay_times=OBS_TIMES,
        coupon_rate=coupon_rate,
        coupon_barrier=COUPON_BARRIER,
        autocall_barrier=AUTOCALL_BARRIER,
        ki_barrier=KI_BARRIER,
        notional=NOTIONAL,
        memory=MEMORY,
    )
    spec.validate()
    return spec


# ---------------------------------------------------------------------------
# Marché et modèle : VALEURS DE TRAVAIL, à remplacer par les données du jour
# ---------------------------------------------------------------------------

MARKET = dict(
    s0=100.0,       # spot à remplacer
    r=0.025,        # taux continu à remplacer par la courbe du jour
    q=0.0,          # dividende continu à remplacer
)

# Heston de travail. Condition de Feller vérifiée : 2 * kappa * theta = 0.20 >= xi^2 = 0.16
HESTON_WORKING = dict(
    v0=0.04,
    kappa=2.5,
    theta=0.04,
    xi=0.40,
    rho=-0.70,
)


def default_params() -> HestonParams:
    """Paramètres Heston de travail. À remplacer après calibration."""
    p = HestonParams(**MARKET, **HESTON_WORKING)
    p.validate()
    return p


# ---------------------------------------------------------------------------
# Réglages de calcul : partagés pour que les comparaisons aient un sens
# ---------------------------------------------------------------------------

# Alexis (moteur)
ALEXIS_SETTINGS = dict(
    n_paths=200_000,
    seed=0,
    steps_per_year=52,          # grille hebdomadaire, incluant les dates d'observation
    antithetic=False,           # activé seulement dans la phase de réduction de variance
)

# Valérian (référence indépendante)
REFERENCE_SETTINGS = dict(
    n_paths=200_000,
    seed=1,                     # graine différente de celle d'Alexis
    steps_per_year=252,         # quotidien, plus fin pour réduire le biais de discrétisation
)

# Critère de concordance entre les deux implémentations
ACCEPTANCE_SIGMA = 2.0          # |prix A - prix R| <= 2 * sqrt(se_A^2 + se_R^2)

# Grecs
GREEK_BUMPS = dict(
    spot_rel=0.01,              # ±1 % du spot, différences centrées
    vol_abs=0.01,               # ±1 point sur sqrt(v0), différences centrées
    n_paths=200_000,
    seed=0,                     # même graine pour tous les prix bumpés
    robustness_spot_rel=0.005,  # second bump, pour vérifier la stabilité
)

# Cas de test communs (utilisés pour localiser une erreur)
TEST_CASES = {
    "sans_memoire": "memory=False, mêmes barrières",
    "sans_ki": "ki_barrier=1e-6 (jamais atteinte), mêmes autres paramètres",
    "vol_faible": "v0=theta=0.0001, xi=0.01 : prix presque déterministe",
}
