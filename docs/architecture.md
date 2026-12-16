# Architecture — de l'attaque a la remediation

Vue d'ensemble conceptuelle de la chaine, de l'insertion de la carte jusqu'a
la remediation. Le detail d'implementation du payload n'est pas documente
ici (voir l'avertissement du README).

1. **Declenchement (T+0s)** — insertion de la carte, reconnue comme
   peripherique HID standard.
2. **Execution initiale et persistance (T+0-5s)** — installation d'une
   backdoor avec deux mecanismes de persistance (cle de registre Run +
   tache planifiee).
3. **Canal C2 (T+5-60s)** — polling HTTP periodique (toutes les 60s) vers un
   serveur de commande controle, en attente d'instructions (shell, upload,
   download, recon).
4. **Pivot sans fil** — declenchement automatique du module BLE de la carte
   pour scanner et interagir avec les appareils du lab a proximite.
5. **Persistance longue duree** — montage d'un rogue AP avec portail
   captif, donnant un second point d'acces independant du poste initial.
6. **Detection (Oracle Watch)** — les regles Sigma de `detection/sigma-rules/`
   captent independamment : creation de cle de registre, creation de tache
   planifiee, beaconing HTTP regulier.
7. **Correlation** — les trois alertes sont reliees en une seule timeline
   d'incident plutot que trois signaux isoles.
8. **Rapport d'incident automatique** — genere via gotham-agents (Gordon
   cote GRC, Oracle cote detection).
9. **Remediation** — isolation de la machine, suppression des mecanismes de
   persistance, terminaison du canal C2, desactivation du rogue AP, revue
   post-incident.
10. **Boucle gouvernance** — implications en termes de politique de
    securite (controle des ports USB, surveillance des beacons BLE
    inconnus, etc.).
