# Design — calendrier-piscine-blain

## Objectif

Publier un calendrier iCalendar des créneaux d'ouverture du bassin sportif de la
piscine de Blain, à une URL stable et publique, abonnable dans Proton Calendar
(et autres). Le calendrier doit être facile à faire évoluer dans le temps.

## Décisions

- **Hébergement : GitHub Pages** (`https://vincent-lahaye.github.io/calendrier-piscine-blain/piscine-blain.ics`).
  Sert le bon type MIME et une URL propre. Proton resynchronise seul (~16 h).
- **Source de vérité : ce dépôt public, auto-contenu.** Des horaires de piscine
  sont publics : aucun enjeu de confidentialité. Un pointeur vit dans l'atelier
  (`kb/projets/piscine-blain/`).
- **Données en YAML, ICS généré.** On n'édite jamais l'ICS à la main. Trois
  fichiers de données lisibles + un générateur Python reproductible.

## Architecture

```
data/horaires.yml    -> 3 grilles de créneaux (scolaire, petites_vacances, grandes_vacances)
data/periodes.yml    -> mapping plage de dates -> grille (calé sur le calendrier zone B) + horizon
data/exceptions.yml  -> jours fériés + fermetures exceptionnelles
scripts/generate.py  -> lit les YAML, émet un VEVENT par créneau, exclut fermetures -> piscine-blain.ics
.github/workflows/   -> régénère l'ICS à chaque push touchant data/ (édition GitHub UI possible)
```

Le générateur produit un iCalendar RFC 5545 : VTIMEZONE Europe/Paris (DST géré),
un VEVENT par créneau avec UID stable, pliage de lignes à 75 octets. `DTSTAMP`
est fixe pour garder des diffs propres. `--check` vérifie que l'ICS committé est
à jour (utilisable en CI).

## Périmètre et hypothèses

- Bassin sportif uniquement.
- Horizon : 2026-07-15 → 2027-07-02. Horaires de la brochure 2025-2026 projetés
  sur l'année scolaire 2026-2027.
- Les heures de fin sont les heures d'évacuation des bassins (source officielle).
- **Incertitudes flaggées** (cf. README) : grille d'été identique aux petites
  vacances sur le site officiel ; pont de l'Ascension 2027 déduit du schéma 2026.

## Sources

- Horaires : page officielle Pays de Blain Communauté.
- Vacances zone B : `Zone-B.ics` officiel (Éducation nationale / OpenDataSoft).
