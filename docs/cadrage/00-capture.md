# 00 — Capture de l'idée

- Date : 2026-11-28
- Porteur : Grégory
- Dimensionnement : side-project perso, cadré en une ou deux sessions. À revoir si la cible dépasse Grégory lui-même.

Légende : `[dit]` = Grégory l'a dit (avec la date) · `[source]` = lien ou document · `[hypothèse]` = à vérifier.

## L'idée, dans ses mots `[dit 2026-11-28]`

> Je suis quelqu'un depuis très jeune qui a toujours adoré les mangas et qui a toujours adoré dessiner et
> reproduire des personnages de mes mangas préférés. Ces dessins au crayon et coloriés en noir plus ou moins
> appuyé qui reproduisent ce style manga. Et en fait je me disais : est-ce que ce serait possible de développer
> une application, et est-ce que ça n'existe pas, une application qui pourrait permettre de prendre une image
> d'un dessin existant, que ce soit une capture d'un manga ou d'un dessin trouvé ailleurs sur internet ou en
> physique, et, grâce à des recherches complètes et détaillées et des réflexions approfondies sur les manières
> connues comme les plus optimales et basées sur les vidéos de step by step de dessin qu'on voit, d'avoir une
> application qui va analyser la photo ou la capture du dessin et réfléchir dessus pour en ressortir le step by
> step le plus cohérent et à l'état de l'art de l'implémentation pas à pas de ce dessin, pour que la personne
> puisse essayer elle-même de le dessiner en suivant le step by step le plus à même de lui permettre d'avancer
> pas à pas dans le dessin et la coloration. Avoir par exemple ces images tirées de manga et en déduire la
> meilleure manière de les implémenter à l'état de l'art du dessin, de l'implémentation d'un dessin recopié au
> fur et à mesure, que ce soit dans un format step by step à base d'images successives ou en vidéo
> d'implémentation au fur et à mesure.

(Orthographe corrigée, rien de reformulé.)

## Ce qui est dit

- **Pour qui** `[dit 2026-11-28]` : lui-même d'abord (il dessine et reproduit des personnages de manga depuis l'enfance), puis « la personne » qui veut le dessiner elle-même. La cible au-delà de lui n'est pas précisée.
- **Sa pratique** `[dit 2026-11-28]` : dessin au crayon, des noirs plus ou moins appuyés pour retrouver le style manga.
- **Ses questions** `[dit 2026-11-28]` :
  1. Est-ce faisable de développer ça ?
  2. Est-ce que ça n'existe pas déjà ? (→ phase 2, recherche ciblée)

## Pas encore dit

- Pourquoi maintenant.
- Le temps qu'il accepte d'y mettre (l'appétit).
- Les contraintes : budget, plateforme (mobile ou web), usage perso ou public, gratuit ou payant.

## La solution qu'il a déjà en tête — une hypothèse, pas le point de départ

- **Entrée** : la photo ou la capture d'un dessin existant (case de manga, image trouvée sur internet, dessin sur papier).
- **Traitement** : l'appli analyse l'image et « réfléchit » à partir des méthodes connues comme les meilleures, en s'inspirant des vidéos de dessin pas à pas.
- **Sortie** : le pas-à-pas le plus cohérent pour reproduire ce dessin, du trait jusqu'à la coloration (les noirs), sous forme d'images successives ou d'une vidéo de construction progressive.
- **Exigence de qualité** : une décomposition « à l'état de l'art » des techniques de dessin.

## Matériau joint `[dit 2026-11-28]`

Trois exemples de dessins qu'il voudrait pouvoir reproduire, copiés dans `exemples/` :

| Fichier | Contenu |
|---|---|
| `01-dbz-kamehameha-pere-fils.jpg` | Dragon Ball Z : Goku et Gohan lancent le Kamehameha ensemble. Pose en raccourci, mains au premier plan, trames, lignes de vitesse, grande onomatopée. |
| `02-dbz-goku-ssj-freeza.jpg` | Dragon Ball Z : Goku Super Saiyan qui crie « Freeza ». Grands aplats noirs (vêtements déchirés), hachures, texte. |
| `03-naruto-itachi-sasuke.jpg` | Naruto : Itachi touche le front de Sasuke. Deux personnages, cheveux en aplats noirs, décor en fond gris, pluie, onomatopées. |

`[hypothèse]` Ces exemples mélangent plusieurs couches que sa pratique (crayon et noirs appuyés) ne couvre peut-être pas toutes : trait encré, aplats, trames, hachures, lignes de vitesse, texte et décor. À vérifier avec lui : qu'est-ce qu'il veut reproduire dans ces images, et qu'est-ce qu'il laisse de côté ?
