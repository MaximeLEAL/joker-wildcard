#!/usr/bin/env python3
"""
Joker Wildcard - generateur de rapport d'incident automatique.

Interroge l'API Wazuh pour les alertes du groupe "incident_joker_wildcard"
(regle 100013, voir detection/wazuh-rules/local_rules.xml) et genere un
rapport Markdown lisible, pret a etre joint au livrable du projet ou
transmis a l'agent "Gordon" (gotham-agents) pour la partie GRC.

Usage :
    python generate_incident_report.py --since "2026-12-16T00:00:00"

Necessite :
    pip install requests
    variables d'environnement WAZUH_API_URL, WAZUH_USER, WAZUH_PASSWORD
"""

import argparse
import os
import sys
from datetime import datetime, timezone

import requests

WAZUH_API_URL = os.environ.get("WAZUH_API_URL", "https://localhost:55000")
WAZUH_USER = os.environ.get("WAZUH_USER", "")
WAZUH_PASSWORD = os.environ.get("WAZUH_PASSWORD", "")


def get_auth_token() -> str:
    resp = requests.post(
        f"{WAZUH_API_URL}/security/user/authenticate",
        auth=(WAZUH_USER, WAZUH_PASSWORD),
        verify=False,
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()["data"]["token"]


def fetch_incident_alerts(token: str, since: str) -> list[dict]:
    """Recupere les alertes du groupe incident_joker_wildcard depuis `since`."""
    headers = {"Authorization": f"Bearer {token}"}
    params = {
        "q": "rule.groups=incident_joker_wildcard",
        "date": since,
        "limit": 100,
        "sort": "-timestamp",
    }
    resp = requests.get(
        f"{WAZUH_API_URL}/alerts",
        headers=headers,
        params=params,
        verify=False,
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json().get("data", {}).get("affected_items", [])


def fetch_related_alerts(token: str, agent_id: str, since: str) -> list[dict]:
    """Recupere les alertes individuelles (100010, 100011, 100012) du meme agent
    pour reconstruire la timeline complete de l'incident."""
    headers = {"Authorization": f"Bearer {token}"}
    params = {
        "q": f"agent.id={agent_id};rule.id=100010,100011,100012",
        "date": since,
        "limit": 50,
        "sort": "+timestamp",
    }
    resp = requests.get(
        f"{WAZUH_API_URL}/alerts",
        headers=headers,
        params=params,
        verify=False,
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json().get("data", {}).get("affected_items", [])


def render_markdown_report(incidents: list[dict], get_timeline) -> str:
    now = datetime.now(timezone.utc).isoformat()
    lines = [
        "# Rapport d'incident — Joker Wildcard",
        f"\nGenere automatiquement le {now}\n",
    ]

    if not incidents:
        lines.append("Aucun incident correle trouve sur la periode demandee.")
        return "\n".join(lines)

    for i, inc in enumerate(incidents, start=1):
        agent = inc.get("agent", {}).get("name", "inconnu")
        agent_id = inc.get("agent", {}).get("id", "")
        ts = inc.get("timestamp", "")
        lines.append(f"## Incident {i} — agent `{agent}` ({ts})")
        lines.append("")
        lines.append("**Timeline reconstituee :**\n")

        timeline = get_timeline(agent_id)
        rule_labels = {
            "100010": "Persistance - cle de registre Run",
            "100011": "Persistance - tache planifiee",
            "100012": "C2 - beaconing HTTP periodique",
        }
        for event in timeline:
            rule_id = str(event.get("rule", {}).get("id", ""))
            label = rule_labels.get(rule_id, event.get("rule", {}).get("description", rule_id))
            lines.append(f"- `{event.get('timestamp', '')}` — {label}")

        lines.append("\n**Niveau de severite :** critique (regle 100013)\n")
        lines.append("---\n")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since", required=True, help="Date de debut, format ISO 8601")
    parser.add_argument("--output", default="incident_report.md")
    args = parser.parse_args()

    if not WAZUH_USER or not WAZUH_PASSWORD:
        print("Erreur : variables WAZUH_USER / WAZUH_PASSWORD manquantes.", file=sys.stderr)
        sys.exit(1)

    token = get_auth_token()
    incidents = fetch_incident_alerts(token, args.since)

    def get_timeline(agent_id: str) -> list[dict]:
        return fetch_related_alerts(token, agent_id, args.since)

    report = render_markdown_report(incidents, get_timeline)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"Rapport genere : {args.output} ({len(incidents)} incident(s))")


if __name__ == "__main__":
    main()
