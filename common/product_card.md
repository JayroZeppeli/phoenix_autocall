# Fiche produit figée : Phoenix Memory Autocall, action unique

Version 1.0, date de valorisation 17 décembre 2026.
Validée par : ______ (Alexis) et ______ (Valérian)

Les valeurs de marché sont des valeurs de travail. Elles seront remplacées par les données du jour, avec leur source et leur date.

## 1. Produit

| Paramètre | Valeur | Justification |
|---|---|---|
| Sous-jacent | Action unique (ticker à fixer) | Périmètre du projet |
| Nominal | 1 | Calculs en multiples du nominal |
| Maturité | 5 ans | Format de marché standard ; les barrières step-down ont un effet visible sur 5 ans |
| Observations | Trimestrielles, 20 dates (0,25 ; 0,50 ; … ; 5,00 ans) | Standard de marché, 20 dates suffisent à calibrer la mécanique mémoire |
| Paiement | Même jour que l'observation | Simplifie le code. Un décalage de quelques jours peut être ajouté plus tard sans changer la logique |
| Coupon | Coupon équitable à calculer, valeur provisoire 2 % par trimestre | Le coupon de marché est celui qui rend le prix égal au nominal (`fair_coupon`) |
| Mémoire | Oui | Coupons manqués reportés et versés à la prochaine observation favorable |
| Non-call | 1 an (4 premières observations) | Pratique courante : pas de rappel avant un an, pour laisser le coupon s'accumuler |

## 2. Barrières step-down

| Période | Barrière de coupon | Barrière de rappel |
|---|---|---|
| Année 1 | 80 % | Non-call |
| Année 2 | 80 % | 100 % |
| Année 3 | 75 % | 95 % |
| Année 4 | 75 % | 90 % |
| Année 5 | 70 % | 85 % |

Les barrières sont exprimées en fraction du spot initial. Les observations ont lieu à la date indiquée, pas en continu.

**Justification :** la barrière de coupon baisse pour que le coupon reste fréquent et attractif pour l'investisseur sur la durée. La barrière de rappel baisse pour que le produit soit rappelé plus souvent dans le temps, ce qui écourte la durée moyenne d'exposition.

## 3. Barrière de protection

- Niveau : 60 % du spot initial.
- Type : européenne, évaluée uniquement à maturité.
- Remboursement à maturité si S_T ≥ 60 % : nominal.
- Sinon : nominal × S_T / S0.

**Justification :** une barrière américaine (continue) est plus réaliste pour un produit commercialisé, mais elle est plus lourde à simuler et sort du périmètre de quatre jours. La barrière européenne est une simplification à signaler dans le rapport.

## 4. Logique de paiement

À chaque date d'observation k, avec S_k le spot :

1. **Rappel** : si S_k ≥ barrière de rappel_k, le produit est remboursé : nominal, plus le coupon courant, plus la mémoire accumulée (si activée). Le produit s'arrête.
2. **Coupon** : sinon, si S_k ≥ barrière de coupon_k, on verse le coupon de la période, plus la mémoire accumulée. La mémoire est remise à zéro.
3. **Mémoire** : sinon, le coupon de la période n'est pas versé. Il est ajouté à la mémoire.
4. **Maturité** : à la dernière date, si le produit n'a pas été rappelé, on applique d'abord la règle 1 (rappel à maturité si S_T ≥ barrière de rappel), puis la règle 2, puis le remboursement final décrit à la section 3.

**Choix à noter :**
- Les conditions utilisent « supérieur ou égal ».
- À maturité, la logique de rappel s'applique à la date finale, pour éviter un cas particulier dans le code.
- Les flux sont actualisés à leur date de paiement, avec le taux sans risque continu.

## 5. Marché et modèle

| Paramètre | Valeur de travail | À remplacer par |
|---|---|---|
| Spot S0 | 100 | Cours de clôture du jour |
| Taux r | 2,5 % continu, constant | Courbe de taux du jour, taux de la maturité la plus proche |
| Dividende q | 0 % | Dividende implicite du jour |
| Heston | v0 = 0,04 ; κ = 2,5 ; θ = 0,04 ; ξ = 0,40 ; ρ = −0,70 | Calibration sur la surface de vol du jour |

**Vérification :** la condition de Feller est satisfaite (2κθ = 0,20 ≥ ξ² = 0,16). Elle n'est pas obligatoire, mais elle évite une variance proche de zéro qui fragilise la simulation.

**Justification des taux constants :** ils suffisent pour la première version. Les taux stochastiques sont hors périmètre des quatre jours.

## 6. Réglages de calcul

| Calcul | Paramètres | Raison |
|---|---|---|
| Moteur (Alexis) | 200 000 trajectoires, graine 0, grille hebdomadaire (52 pas par an) | Précision suffisante pour le développement |
| Référence (Valérian) | 200 000 trajectoires, graine 1, grille quotidienne (252 pas par an) | Biais de discrétisation réduit, graine différente pour que les erreurs ne se corrèlent pas |
| Critère de concordance | \|prix moteur − prix référence\| ≤ 2 × √(se_moteur² + se_référence²) | Test statistique standard |
| Grecs | Différences centrées, spot ±1 %, vol ±1 point, même graine pour tous les bumps | Précision d'ordre 2 ; graine commune pour éviter le bruit entre bumps |
| Test de robustesse | Spot ±0,5 %, comparé aux résultats à ±1 % | Détecte le bruit ou la discontinuité des barrières |

**Convergence :** le moteur tourne d'abord à 52 pas par an pour le développement. Une fois la concordance établie, la convergence est testée jusqu'à 252 pas par an.

## 7. Cas de test communs

| Cas | Configuration | Ce qu'il permet de vérifier |
|---|---|---|
| Sans mémoire | memory = False, autres paramètres inchangés | Logique de coupon sans report |
| Sans protection | KI = 10⁻⁶, jamais atteinte | Logique de rappel et de coupon, sans perte en capital |
| Volatilité faible | v0 = θ = 0,0001, ξ = 0,01 | Prix presque déterministe, comparable à une formule fermée |

Si la concordance échoue sur l'un de ces cas, on localise l'erreur avant de regarder le cas complet.

## 8. Points ouverts (à trancher avant le jour 2)

- Ticker et données de marché du jour.
- Validation de la fiche par les deux.
- Choix de l'action ou de l'indice comme sous-jacent (une action individuelle implique un dividende à modéliser ; un indice de rendement total peut simplifier).
