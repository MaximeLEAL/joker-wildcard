"""
Generateur de rapport d'incident automatique pour Oracle Watch.

Prend en entree les alertes correlees (issues des regles Sigma de ce repo)
et produit un rapport Markdown structure, pret a etre partage ou archive.

Usage :
    python incident-report.py alerts.json > rapport_incident.md

Format d'entree attendu (alerts.json) : une liste d'alertes, chacune avec
au minimum {"rule_id", "rule_title", "timestamp", "severity", "details"}.
"""

import json
import sys
from datetime import datetime
from collections import defaultdict


SEVERITY_ORDER = {"low": 0, "medium": 1, "high": 2, "critical": 3}


def load_alerts(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def correlate_by_window(alerts: list[dict], window_seconds: int = 90) -> list[list[dict]]:
    """Regroupe les alertes dont les timestamps sont proches (meme incident probable)."""
    sorted_alerts = sorted(alerts, key=lambda a: a["timestamp"])
    groups: list[list[dict]] = []
    current_group: list[dict] = []
    last_ts = None

    for alert in sorted_alerts:
        ts = datetime.fromisoformat(alert["timestamp"])
        if last_ts is None or (ts - last_ts).total_seconds() <= window_seconds:
            current_group.append(alert)
        else:
            groups.append(current_group)
            current_group = [alert]
        last_ts = ts

    if current_group:
        groups.append(current_group)

    return groups


def render_incident_group(group: list[dict], index: int) -> str:
    start = group[0]["timestamp"]
    end = group[-1]["timestamp"]
    max_severity = max(group, key=lambda a: SEVERITY_ORDER.get(a.get("severity", "low"), 0))

    lines = [
        f"## Incident {index} — {start} a {end}",
        "",
        f"**Severite maximale** : {max_severity.get('severity', 'inconnue')}",
        f"**Nombre d'alertes correlees** : {len(group)}",
        "",
        "### Timeline",
        "",
    ]

    for alert in group:
        lines.append(
            f"- `{alert['timestamp']}` — **{alert.get('rule_title', alert.get('rule_id'))}** "
            f"({alert.get('severity', 'inconnue')}) : {alert.get('details', '')}"
        )

    lines.append("")
    lines.append("### Techniques ATT&CK identifiees")
    lines.append("")
    tags = sorted({t for a in group for t in a.get("tags", [])})
    for tag in tags:
        lines.append(f"- `{tag}`")

    lines.append("")
    return "\n".join(lines)


def render_report(groups: list[list[dict]]) -> str:
    header = [
        "# Rapport d'incident — Oracle Watch",
        "",
        f"Genere automatiquement le {datetime.now().isoformat(timespec='seconds')}",
        "",
        f"**{len(groups)} incident(s) correle(s) detecte(s)** a partir de "
        f"{sum(len(g) for g in groups)} alerte(s) individuelle(s).",
        "",
        "---",
        "",
    ]
    body = [render_incident_group(g, i + 1) for i, g in enumerate(groups)]
    return "\n".join(header) + "\n---\n\n".join(body)


def main():
    if len(sys.argv) != 2:
        print("Usage : python incident-report.py alerts.json", file=sys.stderr)
        sys.exit(1)

    alerts = load_alerts(sys.argv[1])
    groups = correlate_by_window(alerts)
    report = render_report(groups)
    print(report)


if __name__ == "__main__":
    main()
