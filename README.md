# JOKER WILDCARD

Une carte (ESP32-S3) qui devient une equipe de red team autonome : une seule
insertion USB declenche une chaine d'attaque physique-vers-sans-fil (HID ->
persistance -> C2 -> pivot BLE -> rogue AP), entierement observee et
correlee par un SIEM personnel (Oracle Watch).

Projet realise dans le cadre d'un sprint cybersecurite personnel, en
environnement isole et autorise (voir `docs/cadrage.md`).

## Ce que demontre ce projet

Pas l'attaque en elle-meme (chaque technique individuelle est connue et
documentee publiquement), mais deux choses plus rares :

1. Le chainage automatique des trois vecteurs depuis un seul point d'entree.
2. La correlation cote detection : trois alertes isolees deviennent un seul
   incident avec une timeline complete, plutot que trois signaux sans lien
   apparent.

## Structure du repo

```
joker-wildcard/
  docs/
    cadrage.md            # fiche d'autorisation et perimetre du test
    architecture.md       # schema de la chaine d'attaque -> detection
  detection/
    sigma-rules/          # regles Sigma (format generique)
    wazuh-rules/          # regles Wazuh reelles (local_rules.xml) pour Oracle Watch
  reporting/
    generate_incident_report.py  # genere le rapport d'incident depuis l'API Wazuh
  firmware/               # code de la carte (prive, non versionne sur un repo public)
  media/                  # captures / video de demonstration
```

## Statut d'avancement

- [x] Cadrage et autorisation
- [x] Payload de base (declencheur + persistance + C2)
- [ ] Pivot BLE automatique (firmware, cote Maxime)
- [ ] Rogue AP + API /etat (firmware, cote Maxime)
- [x] Regles de detection ecrites (Sigma + Wazuh), integration reelle a tester
- [x] Script de rapport d'incident automatique (couvre persistance + C2 ; BLE/rogue AP a ajouter une fois leur journalisation connue)
- [x] Script de demonstration filmee pret (docs/demo-script.md), tournage a faire

## Avertissement

Ce projet est execute exclusivement dans un environnement de lab personnel
isole, avec autorisation explicite du proprietaire (moi-meme). Le code
offensif n'est pas publie dans ce repo pour des raisons de responsabilite
(pas de mode d'emploi reutilisable hors contexte).
