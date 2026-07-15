# Calendrier — Piscine de Blain (bassin sportif)

Calendrier des créneaux d'ouverture du **bassin sportif** du Centre Aquatique
Canal Forêt à Blain (44130), au format iCalendar, prêt à abonner dans Proton
Calendar (ou Google, Apple, Outlook).

> Bassin sportif uniquement. Le bassin ludique n'est pas couvert.

## S'abonner (URL stable)

```
https://vincent-lahaye.github.io/calendrier-piscine-blain/piscine-blain.ics
```

Une fois abonné, l'application récupère automatiquement les mises à jour
(Proton resynchronise environ toutes les 16 h). Pas besoin de réimporter quand
le calendrier évolue.

**Proton Calendar** : Réglages → Calendriers → Autres calendriers → *Ajouter un
calendrier depuis une URL* → coller l'adresse ci-dessus.

**Google Agenda** : à côté de « Autres agendas » → `+` → *À partir de l'URL* →
coller → *Ajouter un agenda*.

**Apple (iPhone/iPad)** : Calendriers → Ajouter un calendrier → *Ajouter un
calendrier avec abonnement* → coller l'adresse.

**Apple (Mac)** : Fichier → *Nouvel abonnement à un calendrier* → coller.

**Outlook (web)** : Ajouter un calendrier → *S'abonner à partir du web* → coller.

## Ce que couvre le calendrier

- Les **horaires en période scolaire**.
- Les **horaires des petites vacances** (zone B, académie de Nantes).
- Les **horaires des grandes vacances** (été).
- Les **jours fériés** et **fermetures exceptionnelles** connues (créneaux retirés).

Les heures de fin de chaque créneau correspondent à l'**évacuation des bassins**
(la dernière minute où l'on peut nager). La caisse ferme 30 min avant la fin.

Horizon couvert : du 15 juillet 2026 au 2 juillet 2027. Les horaires reprennent
la brochure de la saison 2025-2026, projetée sur l'année scolaire 2026-2027 ;
à rafraîchir quand la piscine publie une nouvelle brochure.

## Deux points à confirmer par téléphone (02 28 05 39 01)

1. **Grille d'été.** Le site officiel affiche pour l'été exactement la même grille
   que les petites vacances. On l'a donc reprise à l'identique. Si l'été a en
   réalité des horaires élargis (dimanche ouvert, etc.), il faut les confirmer.
2. **Pont de l'Ascension 2027** (vendredi 7 mai 2027) marqué fermé par déduction
   du comportement 2026. À confirmer.

## Faire évoluer le calendrier

On ne modifie **jamais** `piscine-blain.ics` à la main. On édite les données,
puis on régénère.

1. Modifier les fichiers de `data/` :
   - `horaires.yml` — les 3 grilles de créneaux du bassin sportif.
   - `periodes.yml` — quelle grille s'applique à quelle plage de dates + l'horizon.
   - `exceptions.yml` — jours fériés et fermetures.
2. Régénérer :
   ```bash
   pip install -r requirements.txt   # une seule fois
   python scripts/generate.py
   ```
3. Committer et pousser `data/` **et** `piscine-blain.ics`.

À chaque push touchant `data/` ou le script, un workflow GitHub Actions
régénère l'ICS et le committe si besoin (donc éditer un YAML directement depuis
l'interface GitHub suffit à mettre à jour le calendrier).

## Source des données

Page horaires officielle du Pays de Blain Communauté :
<https://www.pays-de-blain.com/decouvrir-et-se-divertir/centre-aquatique/horaires/>

Dates des vacances scolaires zone B (académie de Nantes) : calendrier officiel
`Zone-B.ics` de l'Éducation nationale (data.gouv.fr / OpenDataSoft).
