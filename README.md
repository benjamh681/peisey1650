# Peisey 1650

Site de l'appartement à Peisey-Vallandry : https://peisey1650.com

## Ce qui se met à jour tout seul

Toutes les 4 heures, GitHub relit le calendrier Airbnb et met à jour les semaines libres.
Le lien du calendrier est privé : il est rangé dans *Settings > Secrets and variables > Actions*, sous le nom `AIRBNB_ICAL`. Ne l'écrivez jamais dans un fichier du dépôt.

## Ce qui se change à la main

- **Les prix** : `prix.json`. Une ligne par samedi d'arrivée, avec le prix de la nuit affiché sur Airbnb. `null` : la semaine s'affiche « sur Airbnb » si elle se libère.
- **Les frais de ménage** : `menage`, dans le même fichier.
- **Les textes et les photos** : dossier `site`.

Tout changement enregistré sur la branche `main` est en ligne en une à deux minutes.

## Lancer une mise à jour tout de suite

Onglet *Actions*, « Mettre le site à jour », puis *Run workflow*.

Photos et textes : tous droits réservés.

## Statistiques de visite

Les visites et les clics vers Airbnb sont comptés par GoatCounter : https://peisey1650.goatcounter.com (accès privé, même connexion que l'autre site du compte). Pour ne pas compter ses propres visites, ouvrir une fois https://peisey1650.com/#toggle-goatcounter sur chaque appareil.
