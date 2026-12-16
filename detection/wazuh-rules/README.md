# Regles Wazuh — integration Oracle Watch

## Installation

1. Copier `local_rules.xml` dans `/var/ossec/etc/rules/` sur le manager
   Wazuh (Oracle Watch).
2. Verifier la syntaxe : `/var/ossec/bin/wazuh-logtest`
3. Redemarrer le manager : `systemctl restart wazuh-manager`

## Hypotheses a verifier avec ta config reelle

- **Windows (registre + process creation)** : suppose que les logs
  Sysmon arrivent deja decodes par l'agent Wazuh dans les groupes
  `sysmon_event13` (registre) et `sysmon_event1` (creation de processus).
  Si ton pipeline Sysmon utilise un ID de schema different, ajuster les
  champs `win.eventdata.*`.
- **Suricata (beaconing)** : suppose que les alertes Suricata remontent
  dans le groupe `suricata_alert`. Si Oracle Watch ingere `eve.json`
  autrement (decodeur JSON personnalise), la regle 100012 doit etre
  adaptee au nom de champ reel.
- **BLE et rogue AP** : pas de source standard Wazuh pour ces
  evenements. Il manque une methode de journalisation (la carte envoie
  un log vers un fichier surveille par l'agent Wazuh ? vers un webhook ?
  vers syslog ?). Tant que ce point n'est pas precise, la regle de
  correlation 100013 ne couvre que les 2 premiers vecteurs (persistance
  + C2), pas le pivot BLE ni le rogue AP.

## Prochaine etape

Une fois que tu sais comment la carte journalise le BLE/rogue AP chez
toi, on ajoute un decodeur dedie et on etend la regle 100013 pour
couvrir les 5 signaux plutot que 3.
