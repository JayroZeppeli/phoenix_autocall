# Phoenix Memory Autocall : squelette du projet

Pricing d'un Phoenix Memory Autocall sur action unique, Heston mono-actif, taux déterministes.

## Structure

```
common/types.py              contrat partagé : HestonParams, PhoenixSpec, MCResult
alexis/heston_qe.py          Heston : fonction caractéristique, Fourier, simulation QE
alexis/engine.py             moteur Phoenix : payoff pur + pricing MC
alexis/calibration.py        calibration sur surface de volatilité implicite
valerian/reference_mc.py     référence indépendante (Euler full truncation)
valerian/greeks.py           Grecs par bumps, nombres aléatoires communs
valerian/sensitivities.py    coupon équitable et balayage des paramètres de conception
valerian/variance_reduction.py  variables de contrôle, antithétiques
tests/test_contract.py       tests du contrat, à faire passer le jour 1
```

## Règles de travail

1. **Le fichier `common/types.py` est gelé.** Toute modification passe par les deux.
2. **Chacun ne modifie que ses fichiers.** Alexis : `alexis/`. Valérian : `valerian/`.
3. **Pas d'import croisé.** `valerian/` n'importe jamais `alexis/`, sinon la référence n'est plus indépendante. `valerian/greeks.py` et `sensitivities.py` reçoivent la fonction de pricing en argument.
4. **Les fonctions `NotImplementedError` sont les tâches à faire.** Les fonctions déjà écrites (utilitaires) peuvent servir telles quelles.
5. **Graine commune pour les bumps.** Même seed = mêmes trajectoires, indispensable pour les Grecs.

## Ordre de travail du jour 1

- Alexis : `heston_char_fn`, `price_vanilla_fourier`, puis `simulate_heston_qe`. Objectif : prix vanille juste.
- Valérian : `price_phoenix_reference`, puis les tests de payoff sur trajectoires à la main. Pour tester `phoenix_payoff_from_paths`, il faut d'abord qu'Alexis l'implémente. En attendant, Valérian peut écrire les trajectoires de test et les résultats attendus.
- Les deux : `python -m pytest tests/` doit passer avant de quitter.

## Lancer les tests

```
python -m pytest tests/
```

Depuis la racine du projet, pour que les imports `common.*`, `alexis.*` et `valerian.*` fonctionnent.
