# Horaires de la piscine de Blain (bassin sportif) : calendrier à ajouter à votre agenda

Les **horaires d'ouverture de la piscine de Blain** (Centre Aquatique Canal Forêt,
44130 Blain, Loire-Atlantique) au format **calendrier iCalendar (.ics)**, prêt à
ajouter en un clic à **Proton Calendar, Google Agenda, Apple Calendrier ou Outlook**.

Le calendrier couvre les créneaux du **bassin sportif** en période scolaire,
petites vacances et vacances d'été, jours fériés et fermetures exceptionnelles
retirés automatiquement. Une fois abonné, votre agenda se met à jour tout seul.

**Recherches fréquentes :** horaires piscine Blain, piscine Blain horaires, centre
aquatique Blain, piscine Canal Forêt Blain, horaires bassin sportif Blain, piscine
Blain 44130, calendrier piscine Blain.

## Disclaimer

Calendrier **non officiel**, réalisé à titre personnel pour la commodité des
nageurs de Blain. Il n'est ni édité ni validé par le Pays de Blain Communauté ni
par la piscine. Les horaires sont recopiés depuis la source officielle (voir plus
bas), mais des **fermetures exceptionnelles de dernière minute** peuvent ne pas y
figurer. En cas de doute, vérifiez toujours la page officielle ou appelez la
piscine au **02 28 05 39 01**.

## Dernière mise à jour

**15 juillet 2026.** Horaires recopiés de la brochure officielle de la saison
2025-2026 et projetés sur l'année scolaire 2026-2027. Horizon couvert par le
calendrier : du 15 juillet 2026 au 2 juillet 2027.

## Source des données

Page horaires officielle du **Pays de Blain Communauté** :
<https://www.pays-de-blain.com/decouvrir-et-se-divertir/centre-aquatique/horaires/>

Les grilles ci-dessous sont les captures des horaires officiels publiés sur cette
page. Seule la ligne **Bassin sportif** est reprise dans le calendrier.

**Horaires en période scolaire :**

![Horaires officiels de la piscine de Blain en période scolaire (bassin sportif, bassin ludique, espace bien-être)](docs/sources/horaires-officiels-periode-scolaire.jpg)

**Horaires pendant les vacances (petites vacances et été) :**

![Horaires officiels de la piscine de Blain pendant les vacances scolaires](docs/sources/horaires-officiels-vacances.jpg)

Les dates de bascule entre période scolaire et vacances suivent le **calendrier
scolaire officiel de la zone B** (académie de Nantes), publié par l'Éducation
nationale (fichier `Zone-B.ics` sur data.gouv.fr / OpenDataSoft).

> Les heures de fin de chaque créneau correspondent à l'**évacuation des bassins**
> (la dernière minute où l'on peut nager). La caisse ferme 30 minutes avant.

## Méthode

Le fichier `piscine-blain.ics` n'est jamais écrit à la main : il est **généré**
depuis des données lisibles, ce qui garantit qu'il reste cohérent et facile à
faire évoluer.

- `data/horaires.yml` : les 3 grilles de créneaux du bassin sportif (période
  scolaire, petites vacances, grandes vacances).
- `data/periodes.yml` : quelle grille s'applique à quelle plage de dates (calé sur
  le calendrier zone B) et l'horizon couvert.
- `data/exceptions.yml` : jours fériés et fermetures exceptionnelles.
- `scripts/generate.py` : lit ces fichiers et produit un iCalendar conforme (RFC
  5545), un évènement par créneau, avec fuseau Europe/Paris (changements d'heure
  gérés). Les jours fériés et fermetures sont exclus automatiquement.

Un workflow GitHub Actions régénère l'ICS à chaque modification des données, donc
éditer un fichier YAML depuis GitHub suffit à mettre le calendrier à jour.

## S'abonner (ajouter à votre agenda)

URL d'abonnement stable :

```
https://vincent-lahaye.github.io/calendrier-piscine-blain/piscine-blain.ics
```

Une fois abonné, l'application récupère automatiquement les mises à jour (pas
besoin de réimporter).

- **Proton Calendar** : Réglages, Calendriers, Autres calendriers, *Ajouter un
  calendrier depuis une URL*, coller l'adresse.
- **Google Agenda** : à côté de « Autres agendas », `+`, *À partir de l'URL*,
  coller, *Ajouter un agenda*.
- **Apple (iPhone / iPad)** : Calendriers, Ajouter un calendrier, *Ajouter un
  calendrier avec abonnement*, coller l'adresse.
- **Apple (Mac)** : Fichier, *Nouvel abonnement à un calendrier*, coller.
- **Outlook (web)** : Ajouter un calendrier, *S'abonner à partir du web*, coller.

## Faire évoluer le calendrier

1. Modifier les fichiers de `data/` (voir la Méthode ci-dessus).
2. Régénérer :
   ```bash
   pip install -r requirements.txt   # une seule fois
   python scripts/generate.py
   ```
3. Committer et pousser `data/` et `piscine-blain.ics` (ou laisser le workflow
   régénérer l'ICS au push).

## À confirmer auprès de la piscine (02 28 05 39 01)

- **Grille d'été** : le site officiel affiche pour l'été la même grille que les
  petites vacances. Elle est reprise à l'identique, à confirmer si l'été a des
  horaires élargis.
- **Pont de l'Ascension 2027** (vendredi 7 mai) marqué fermé par déduction du
  comportement 2026.
