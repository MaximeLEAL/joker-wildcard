# Rapport d'incident automatique

`generate_incident_report.py` interroge l'API Wazuh pour les incidents
correles (regle 100013) et genere un rapport Markdown avec la timeline
complete, pret a etre integre a la partie GRC de gotham-agents (agent
Gordon).

## Utilisation

```bash
export WAZUH_API_URL="https://ton-oracle-watch:55000"
export WAZUH_USER="ton_user_api"
export WAZUH_PASSWORD="ton_mot_de_passe"

python generate_incident_report.py --since "2026-12-16T00:00:00" --output incident_report.md
```

## Integration avec gotham-agents

Pour que Gordon (l'agent GRC) consomme ce rapport automatiquement :
appeler ce script en fin de pipeline de detection, puis passer le
fichier `incident_report.md` genere comme contexte d'entree a l'agent.
Le detail exact de l'appel depend de la structure interne de tes
sous-agents (non documentee ici) — a brancher du cote de ta config
gotham-agents.

## Limite actuelle

Le script ne couvre que les 3 signaux ayant une source Wazuh standard
(registre, tache planifiee, beaconing HTTP). Le pivot BLE et le rogue AP
ne sont pas encore inclus dans la timeline — voir
`detection/wazuh-rules/README.md` pour ce qui manque de ton cote.
