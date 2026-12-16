# Fiche de cadrage — Projet JOKER WILDCARD

**Objet** : autorisation de test offensif sur l'environnement personnel Batcave,
dans le cadre du sprint cyber de 2 semaines.

**Cible** : `wayne-ent.local` (lab Active Directory personnel, Batcave),
environnement isole et detenu par moi-meme. Aucun systeme tiers, aucune
cible externe.

**Objectif** : demontrer une chaine d'attaque automatisee a trois vecteurs via
la carte SGP Joker (ESP32-S3), a des fins pedagogiques et de portfolio :

1. BadUSB (injection HID) et installation d'une backdoor
2. BLE (scan puis pivot vers les appareils du lab)
3. Rogue AP (portail captif + API `/etat` exposee uniquement en Tailscale)

**Fenetre d'execution** : J1 a J13 du sprint (16 au 28 decembre 2026).

**Conditions** :

- Tous les tests restent confines au lab Batcave, aucune interaction avec un
  reseau ou systeme hors de cet environnement.
- Journalisation active en continu via Oracle Watch (Wazuh/Suricata/Sysmon)
  pendant toute la duree des tests.
- Arret immediat de tout vecteur en cas d'effet de bord non prevu.
- Les preuves (captures video, logs) servent uniquement un usage
  pedagogique/portfolio.

**Autorisation donnee par** : Maxime Leal, proprietaire et operateur unique de
l'environnement Batcave.

**Date et signature** : ____________
