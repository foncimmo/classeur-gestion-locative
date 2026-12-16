# Classeur de gestion locative

Outil interactif (une seule page HTML) d'après le classeur de Marion : fiches, calculateurs, check-lists, suivi des dossiers, annonces, révision et quiz.

- Site : https://noemieblazy-source.github.io/classeur-gestion-locative/
- Contenu : `src/fiches.json` (les 68 fiches) et `src/template.html` (la page). `python3 build.py` reconstruit `index.html`.
- Mise à jour : une veille mensuelle (le 16 de chaque mois) vérifie les lois et l'IRL et met ce dépôt à jour ; le site suit tout seul.
- Les données de chaque utilisatrice (notes, dossiers, cases cochées) restent dans son navigateur et ne sont jamais dans ce dépôt. Ne pas renommer les clés `gl-*`.

Aide-mémoire, pas un avis juridique ni fiscal.
