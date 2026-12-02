# Note — exemple — 2026-12-02

B2' du pitch : l'exemple public (case Pepper&Carrot sous CC BY 4.0), noté avec la grille
(docs/cadrage/04-grille.md) avant toute publication.

Analyse : ~/analyses/exemple/ ; moteur : moteur-fige-1 (outils et PRINCIPES.md identiques au modèle,
vérifié par `cmp`) ; Opus, aucun refus ; 4 min 28 s ; coût estimé 1,35 $ (`pas-a-pas-cout`, table du
2026-11-30). Case de 2556 × 1786 px ; 14 repères, 19 parties, 4 contrôles, 35 écrans.
Vérificateur (P1 a) : `python3 outils/construire.py` → « couverture non couverte = 0 ». Le vérificateur
complet de P1 a (repères à moins de 0,2 cm, positions écrites = mesures) n'existe pas encore : seule la
couverture est vérifiée par le moteur.

| Élément | Verdict | Erreur nommée (si fausse) / remarque |
|---|---|---|
| 00 Préparation | juste | |
| 01 Cadre et tiers | juste | |
| 02 Masses et axes | juste | |
| 03 Repères | juste | |
| 04 Contrôle c1 | juste | |
| 05 Tête en volume | juste | |
| 06 Corps en volume | juste | |
| 07 Contrôle c2 | juste | |
| Contrôle n° 3 : le visage (écran 12) | juste | |
| Contrôle n° 4 : les bras et les mains (écran 28) | juste | |
| Partie tirée 1 : La main droite (écran 27) | juste | |
| Partie tirée 2 : Le gilet et le buste (écran 20) | juste | |
| Partie tirée 3 : L'avant-bras droit (écran 25) | juste | |

Sortie du tirage (2026-12-02T13:07:45+01:00, `random.SystemRandom().sample` sur les 19 parties) :
`['La main droite', 'Le gilet et le buste', "L'avant-bras droit"]`
Verdict de la case : réussie, parce que les étapes de construction 00 à 07 et les 4 contrôles sont justes,
les 3 parties tirées sont justes et la couverture non couverte vaut 0.

Remarque générale de Grégory : les proportions du dessin sont bonnes. Mais le modèle est un dessin
crayonné, pas toujours appuyé : le rendu final ne reprend pas tous les traits du modèle et donne un
résultat incomplet, contrairement à une case de manga encrée (Goku, Itachi) où tous les traits se voient.
L'analyse le signale aussi : traits du nez trop pâles pour compter comme encre (0 px, fusionné avec la
bouche), revers des manches et bord bas du chapeau très légers.

Écart de montage : `SCHEMA.md` du dossier annonçait 1400 × 800 px (valeur d'exemple recopiée des
instructions) au lieu de 2556 × 1786. L'agent l'a relevé et a travaillé en pixels réels ; l'analyse
n'en dépend pas. Pour les cases suivantes, écrire la taille réelle donnée par Pillow.

Décision de Grégory (2026-12-02) : ce crayonné reste l'exemple public. L'extrait de la fausse porte
montrera surtout la construction et des parties, pas le rendu final incomplet.
