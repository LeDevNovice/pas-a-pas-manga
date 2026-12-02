# Spécification de design — la fausse porte (brouillon)

> Brouillon proposé le 2026-12-02 par l'agent (ligne M1.13, décision Q8 du 2026-11-30), à relire et
> adopter par Grégory avant C1. Adopter = recopier ce contenu dans `docs/specs/design.md`.
> **Portée** : le texte exact de la page et ses états. L'identité visuelle, les couleurs et la mise en
> page ne sont pas dans ce brouillon (question D11).
>
> Conventions :
> - Entre « », le texte exact affiché, au caractère près.
> - Chaque texte porte sa source : `(source : …)`. « proposition » = rédigé par l'agent à partir de la
>   source citée, à trancher par Grégory.
> - `[À TRANCHER Dn]` = un manque, renvoyé à une question du §4. Ce texte n'est pas encore écrit.
> - La page ne nomme aucune série, ni dans le texte visible ni dans ce brouillon (REQ-33, décision Q10).

## 1. La page, dans l'ordre d'affichage

Une seule page, en français seulement, de langue déclarée `lang="fr"`, sans lien ni bouton vers une
autre langue (REQ-38, CA-38). Elle ne dépose aucun cookie (REQ-36) et ne demande aucune donnée de
paiement (REQ-22).

### 1.1 Titre

- Titre de la page (onglet et titre principal) : « Pas-à-pas manga » `[À TRANCHER D1]`
  (source : nom du projet, `AGENTS.md`).

### 1.2 Promesse

(REQ-20 ; CONTEXT.md « Promesse : le texte qui dit ce que fait le service »)

- « Choisissez une case de manga. Recevez son pas-à-pas pour la redessiner au crayon, de la
  construction aux aplats. »
  (source : `AGENTS.md`, phrase de présentation ; docs/cadrage/03-pitch.md, « L'envie » : « on y dépose sa
  case de manga et on reçoit un pas-à-pas fidèle et détaillé » ; proposition, `[À TRANCHER D2]`)
- « Des repères et des contrôles placent les proportions avant le contour : l'erreur se voit tout de
  suite, pas au milieu du dessin. »
  (source : docs/cadrage/03-pitch.md §1, « une erreur de proportion ou de placement […] ne se voit qu'en
  cours de route » et « un échafaudage avant le contour, des repères, des rapports simples et des
  vérifications y répondent » ; proposition, `[À TRANCHER D2]`)
- « Rien n'est inventé : chaque étape reprend les traits de votre case, et à la fin toute l'encre est
  dessinée. »
  (source : docs/cadrage/03-pitch.md §3 « Le principe » : « le dessin n'est jamais inventé […] les étapes
  couvrent 100 % de l'encre » ; proposition, `[À TRANCHER D2]`)

### 1.3 Exemple noté

(REQ-20, CA-20 ; décision Q8 : un extrait du pas-à-pas de l'exemple et sa note)

- Intertitre : « Un exemple » (proposition).
- Présentation : « Quelques étapes d'un pas-à-pas fait sur une case de bande dessinée sous licence
  libre, d'un style proche du manga. »
  (source : docs/cadrage/02-recherche.md R10 §6 : « c'est un style influencé par le manga, pas un manga :
  l'exemple montre la méthode, pas la promesse exacte » ; le dire évite de laisser croire à une case de
  manga ; proposition)
- Extrait : `[À TRANCHER D5]` étapes du pas-à-pas de l'exemple, chacune avec sa légende telle que le
  pas-à-pas l'écrit (source : décision Q8). Elles ne sont connues qu'après B2 et B2'.
- Note : « Note : `[À TRANCHER D4]` » — le résultat de la grille pour cette analyse (source : CONTEXT.md
  « Note » ; docs/cadrage/03-pitch.md §3 « L'exemple public », noté en semaine 3). La forme de la note
  dépend de la grille de A1, pas encore écrite.
- Crédit, juste sous l'extrait (REQ-32, CA-32) :
  - « Dessin d'origine : David Revoy, sous licence CC BY 4.0. » — « CC BY 4.0 » est un lien vers
    `https://creativecommons.org/licenses/by/4.0/deed.fr`.
  - « Voir l'œuvre d'origine. » — lien vers l'œuvre d'origine, adresse `[À TRANCHER D6]`.
  - « Case réduite à ses traits en noir et blanc et découpée en étapes. »
    (source : la licence CC BY 4.0 demande d'indiquer si l'œuvre a été modifiée,
    https://creativecommons.org/licenses/by/4.0/deed.fr ; docs/cadrage/03-pitch.md §3, calque de traits)
  - « David Revoy n'est pas associé à ce projet. »
    (source : REQ-32 ; docs/cadrage/03-pitch.md §3, « sans laisser entendre qu'il soutient le projet »)
  - Le texte visible des liens ne contient ni nom de série ni adresse (REQ-33).

### 1.4 Prix et bouton

(REQ-20, CA-20)

- Prix : « 9,99 € la case » (source : REQ-20 ; « la case » : docs/cadrage/03-pitch.md §3 P2, coût
  médian par case comparé à « un service hébergé à 9,99 € » ; `[À TRANCHER D3]`).
- Bouton : « Commander » (source : REQ-20, texte exact).

### 1.5 Aveu

(REQ-21, CA-21)

- Affiché au clic sur « Commander », avant le formulaire :
  « Ce n'est pas encore ouvert, et rien ne vous sera demandé. »
  (source : REQ-21, texte exact).
- Juste après : « Si l'offre vous intéresse, laissez quelques précisions : elles décideront si le
  service ouvre, et un e-mail vous préviendra s'il ouvre. »
  (source : docs/cadrage/02-recherche.md R10 §4, « offrir une vraie suite […] plutôt qu'une impasse » ;
  « s'il ouvre » : docs/cadrage/03-pitch.md, l'appétit 2 n'est décidé qu'au bilan ; proposition)

### 1.6 Formulaire

(REQ-23, CA-23 ; noms de champs : `docs/specs/technical.md` §4.3)

| Ordre | Libellé exact | Champ | Saisie | Obligatoire | Aide sous le libellé (proposition) |
|---|---|---|---|---|---|
| 1 | « E-mail » | `email` | adresse e-mail | oui (REQ-26) | — |
| 2 | « Case voulue » | `case_voulue` | texte libre | oui (REQ-26) | « La case que vous voudriez dessiner : la série, la scène. » (source : CONTEXT.md « Case voulue ») |
| 3 | « Prix accepté » | `prix_accepte` | nombre libre, suivi de « € », sans liste de choix ni valeur préremplie | oui (REQ-26, REQ-39) | « Le prix que vous accepteriez de payer pour une case, en euros. » |
| 4 | « Abonnement payant à une IA » | `abonnement_ia` | un choix parmi « Claude », « ChatGPT », « Aucun », aucun coché d'avance | oui (REQ-26) | — |
| 5 | « D'où venez-vous ? » | `provenance` | texte libre | `[À TRANCHER D8]` | « Le groupe, le forum ou le site qui vous a mené ici. » |
| 6 | « J'accepte un échange de 20 minutes pour parler de mes dessins. » | `echange_20_min` | case à cocher, décochée d'avance | non (REQ-24) | — |
| 7 | consentement (§1.7) | `consentement` | case à cocher, décochée d'avance | oui (REQ-25) | — |

- Champ caché `canal` : la valeur de `ref` du lien de suivi, sinon `direct` (REQ-27, REQ-37). Rien d'affiché.
- Pas de valeur préremplie dans « Prix accepté » : un exemple chiffré orienterait la réponse
  (proposition).
- Bouton d'envoi : « Envoyer mes précisions » (source : CONTEXT.md « Précisions » ; proposition).
- Les trois choix de l'abonnement reprennent CA-23 (« Claude, ChatGPT, aucun »), avec une majuscule
  à « Aucun » comme premier mot de son choix.

### 1.7 Consentement

(REQ-25 ; docs/cadrage/03-pitch.md §3 « RGPD », « un consentement explicite »)

- « J'accepte que mes réponses soient conservées et utilisées comme l'indique la mention ci-dessous. »
  (proposition)

### 1.8 Mention RGPD

(REQ-29, REQ-30, REQ-31 ; CA-29 à CA-31), placée juste sous le consentement, avant le bouton d'envoi :

- « Vos réponses sont stockées par Forminit, sur des serveurs situés en Irlande (Union européenne). »
  (source : REQ-29 ; ADR-0007 ; relevé de M1.1 du 2026-12-01 : « All submission data is stored on AWS
  servers in Ireland (EU) », https://forminit.com/ et https://forminit.com/security/)
- « Elles servent seulement à vous prévenir de l'ouverture du service et à vous proposer un échange. »
  (source : REQ-30, texte de la règle)
- « Les e-mails seront supprimés au plus tard le 30 juin 2027. » (source : REQ-31 ; décision Q12)
- « La mesure d'audience ne dépose aucun cookie. » (source : REQ-36 ; ADR-0006 ; `[À TRANCHER D10]`)
- `[À TRANCHER D7]` qui est responsable des réponses et comment demander leur suppression.

### 1.9 Messages

| Quand | Où | Texte exact | Source |
|---|---|---|---|
| Envoi avec une ou plusieurs précisions vides | au-dessus du bouton d'envoi ; rien n'est envoyé | « Il manque : `<libellés manquants, dans l'ordre du formulaire, séparés par des virgules>`. » Exemple : « Il manque : Prix accepté. » | REQ-26, CA-26 (le message nomme le champ) ; `[À TRANCHER D12]` |
| E-mail mal formé | idem | « E-mail : cette adresse n'est pas valide. » | ADR-0005, validation `type="email"` ; proposition |
| « Prix accepté » qui n'est pas un nombre positif ou nul | idem | « Prix accepté : indiquez un nombre, en euros. » | REQ-39 ; `[À TRANCHER D13]` |
| Consentement non coché (précisions complètes) | idem ; rien n'est envoyé | « Cochez la case de consentement pour envoyer vos précisions. » | REQ-25, CA-25 ; proposition |
| Envoi accepté par le service de formulaire | à la place du formulaire | « Merci, votre inscription est enregistrée. Un e-mail vous préviendra si le service ouvre. » | REQ-34, CA-34 ; proposition |
| Idem, échange coché | à la suite du message précédent | « Vous avez accepté un échange de 20 minutes : un e-mail vous proposera un moment. » | REQ-24, REQ-30 ; proposition |
| Refus du service, erreur réseau ou aucune réponse en 10 s | au-dessus du bouton d'envoi ; le formulaire reste rempli | « L'inscription a échoué. Vos réponses sont toujours là : réessayez dans quelques secondes. » | REQ-35, CA-35 ; « quelques secondes » : Forminit refuse plus d'un envoi toutes les 5 s par adresse IP (relevé de M1.1) ; proposition |

Quand plusieurs problèmes se cumulent, un seul message s'affiche, le premier de ce tableau qui
s'applique (proposition).

## 2. États

| État | Ce que voit le visiteur | Comment il y entre | Comment il en sort |
|---|---|---|---|
| **Chargée** | Titre, promesse, exemple noté avec son crédit, prix, bouton « Commander ». Ni aveu ni formulaire. | Ouverture de la page ; la visite part vers la mesure d'audience avec l'adresse de la page, `ref` compris (REQ-28). | Clic sur « Commander ». |
| **Formulaire affiché** | Tout l'état « Chargée », puis, sous le bouton, l'aveu, la phrase qui le suit et le formulaire (§1.5 à §1.8). Le bouton « Commander » reste visible ; un nouveau clic ne change rien. | Clic sur « Commander » (REQ-21, CA-21). Retour depuis « Échoué ». Envoi refusé par la page (§1.9) : on reste dans cet état, avec le message. | Envoi valide → « Envoi en cours ». |
| **Envoi en cours** | Le formulaire, champs et bouton d'envoi inactifs ; le bouton d'envoi affiche « Envoi en cours… ». | Envoi valide : précisions complètes et consentement coché. | Réponse acceptée → « Confirmé » ; refus, erreur ou 10 s sans réponse → « Échoué » (REQ-35). |
| **Confirmé** | Le message de confirmation à la place du formulaire (§1.9). L'aveu reste au-dessus. | Le service de formulaire accepte l'inscription (REQ-34, CA-34). | Aucune sortie : recharger la page revient à « Chargée ». |
| **Échoué** | Le formulaire, toujours rempli et de nouveau actif, et le message d'échec (§1.9). | Refus, erreur réseau ou aucune réponse en 10 s (REQ-35, CA-35). | Nouvel envoi → « Envoi en cours ». |

(source des états : ligne M1.13 du plan ; product.md §3.3 ; sorties et contenus : proposition)

## 3. Règles couvertes par ce texte

| Règle | Où |
|---|---|
| REQ-20 | §1.2, §1.3, §1.4 |
| REQ-21 | §1.5, état « Formulaire affiché » |
| REQ-22 | §1, §1.6 (aucun champ de paiement) |
| REQ-23, REQ-39 | §1.6 |
| REQ-24 | §1.6 ligne 6, §1.9 |
| REQ-25, REQ-26 | §1.6, §1.7, §1.9 |
| REQ-27, REQ-37 | §1.6, champ caché `canal` |
| REQ-28 | état « Chargée » |
| REQ-29 à REQ-31 | §1.8 |
| REQ-32 | §1.3, crédit |
| REQ-33 | conventions, §1.3 |
| REQ-34, REQ-35 | §1.9, §2 |
| REQ-36 | §1, §1.8 |
| REQ-38 | §1 |

## 4. Questions pour Grégory

- **D1** — Le nom public de la page est-il « Pas-à-pas manga » ?
- **D2** — Adoptez-vous les trois phrases de la promesse (§1.2) ? Le pitch ne donne aucun texte de
  promesse, seulement son contenu.
- **D3** — Le prix s'affiche-t-il « 9,99 € la case » ? Le pitch dit seulement « 9,99 € » ; « la case »
  vient du calcul de P2, qui compare le coût d'une analyse à ce prix.
- **D4** — Quelle forme a la note de l'exemple (un score, un verdict, une phrase par critère) ? Elle
  dépend de la grille de A1, qui n'est pas encore écrite.
- **D5** — Quelles étapes, et combien, montre l'extrait ? À choisir après B2', sur le pas-à-pas noté.
- **D6** — Quelle adresse pour « l'œuvre d'origine » ? Elle n'est connue qu'une fois la case choisie,
  et l'adresse du site de l'auteur contient le nom de la série. Le texte visible du lien n'en contient
  pas (§1.3). CA-33 parle du « texte visible » : l'adresse cachée derrière le lien vous convient-elle ?
- **D7** — La mention RGPD doit-elle nommer le responsable des réponses et un moyen de demander leur
  suppression ? Aucune règle ne le demande (REQ-29 à REQ-31). Ce serait votre nom et une adresse de
  contact, publiés sur la page : c'est à vous de décider.
- **D8** — « D'où venez-vous ? » est-il obligatoire ? Q9 rend obligatoires « toutes les précisions ».
  Selon CONTEXT.md, les précisions sont l'e-mail, la case voulue, le prix accepté et l'abonnement. Ce
  champ n'en fait pas partie. Proposition : facultatif.
- **D9** — Qui parle sur la page ? Ce brouillon évite « je » et « nous ». L'échange de 20 minutes se
  fait avec vous (CONTEXT.md) : faut-il le dire, et donc vous nommer ?
- **D10** — La mention RGPD doit-elle nommer GoatCounter et son hébergement (Hetzner, Finlande et
  Allemagne, relevé de M1.1) ? Aucune règle ne le demande. Ce brouillon dit seulement qu'il n'y a pas
  de cookie.
- **D11** — La page a-t-elle besoin d'une identité visuelle (couleurs, police, mise en page) écrite
  ici ? ADR-0005 la dit jetable. Proposition : non, une feuille de style minimale suffit.
- **D12** — Validation et REQ-26 : ADR-0005 confie la validation au HTML natif (`required`). Mais le
  navigateur affiche son propre message (« Veuillez renseigner ce champ. »), qui ne nomme pas le champ
  comme le demande CA-26. Proposition : le script affiche « Il manque : … » et remplace les bulles du
  navigateur. Les attributs `required` restent dans le HTML. C'est un choix d'implémentation, à
  confirmer avant C1, puisque l'ADR prime sur l'implémentation et la règle sur le comportement.
- **D13** — « Prix accepté » : accepter « 7,50 » comme « 7.50 » (CA-39 utilise la virgule) ; refuser
  un prix négatif ; zéro est-il une réponse valable ? Proposition : oui, 0 € est un renseignement
  (le visiteur ne paierait pas).
