# === Stage 14: Общая сводка ===
# Project: HydrationTracker
from collections import Counter


def summarize_drinks(records):
    if not records:
        return {"total": 0, "by_volume": {}, "latest": []}

    total = len(records)
    by_volume = Counter()
    latest = []

    for record in records:
        volume = record.get("volume", 0)
        by_volume[str(volume)] += 1
        latest.append(record)

    latest.sort(key=lambda r: r.get("time", ""), reverse=True)
    latest = latest[:5]

    return {
        "total": total,
        "by_volume": dict(sorted(by_volume.items(), key=lambda kv: int(kv[0]), reverse=True)),
        "latest": latest,
    }


def format_summary(summary):
    lines = []

    lines.append(f"Всего записей: {summary['total']}")
    lines.append("")
    lines.append("Распределение по объёму (мл):")

    for volume, count in summary["by_volume"].items():
        bar = "#" * count
        lines.append(f"  {volume:>4} мл — {count} {bar}")

    lines.append("")
    lines.append("Самые свежие записи:")

    if not summary["latest"]:
        lines.append("  (нет записей)")
    else:
        for record in summary["latest"]:
            lines.append(
                f"  {record.get('time', '')} — {record.get('name', '')} "
                f"({record.get('volume', '')} мл)"
            )

    return "\n".join(lines)


def build_summary(records):
    return format_summary(summarize_drinks(records))
