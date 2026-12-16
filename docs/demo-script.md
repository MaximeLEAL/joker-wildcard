# Script de démonstration filmée (J13)

Plan de tournage pour la vidéo bout-en-bout du projet. Objectif : moins de
3 minutes, montage simple, pas de voix off obligatoire (sous-titres suffisent).

## Plan de prise de vue

1. **Plan large (10s)** — le setup : la carte SGP Joker, le poste cible, l'écran
   Oracle Watch visible en arrière-plan, au repos (aucune alerte).
2. **Insertion (5s)** — gros plan sur l'insertion de la carte dans le port USB.
   C'est le seul geste humain de toute la démo.
3. **Attente silencieuse (5-10s)** — plan fixe sur l'écran du poste cible : rien
   ne se passe visuellement, pour bien montrer le caractère furtif de la
   chaîne.
4. **Bascule sur Oracle Watch (15-20s)** — coupe vers le dashboard SIEM au
   moment où les alertes commencent à apparaître, une par une.
5. **Zoom sur la corrélation (10s)** — montrer l'incident unique reconstitué
   (la timeline), pas les alertes individuelles.
6. **Rapport d'incident (10s)** — affichage du rapport Markdown généré
   automatiquement (`incident-report.py`).
7. **Plan de conclusion (10s)** — toi à l'écran ou en voix, une phrase : ce que
   le projet démontre (chaînage + détection corrélée), pas un résumé
   technique complet.

## Ce qu'il ne faut PAS montrer

- Le code source du payload lui-même (ni à l'écran, ni en commentaire).
- Toute information permettant de reproduire l'attaque telle quelle.

## Overlay texte suggéré (sous-titres)

- "Une seule insertion USB."
- "Trois vecteurs, une seule chaîne."
- "Oracle Watch corrèle en moins de 2 minutes."
- "D'une alerte isolée à un incident complet."
