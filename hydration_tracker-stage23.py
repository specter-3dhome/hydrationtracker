# === Stage 23: Рекомендации ===
# Project: HydrationTracker
import datetime
from collections import Counter


def recommend_next_action(drinks, goal_ml, now=None):
    now = now or datetime.datetime.now()
    today = now.date()
    total = sum(int(d.get("объём", 0)) for d in drinks if d.get("дата") == today)
    remaining = goal_ml - total
    if remaining <= 0:
        return {
            "действие": "выпить",
            "причина": "цель на сегодня достигнута",
            "осталось_мл": 0,
        }
    next_minute = 15
    for d in sorted(
        (d for d in drinks if d.get("дата") == today),
        key=lambda d: datetime.datetime.strptime(
            d.get("время", "00:00"), "%H:%M"
        ),
    ):
        t = datetime.datetime.combine(today, datetime.time.fromisoformat(d.get("время", "00:00")))
        next_minute = max(1, (t - now).total_seconds() // 60)
    if next_minute <= 0:
        return {
            "действие": "выпить",
            "причина": "пора допить ближайший напиток",
            "осталось_мл": remaining,
        }
    return {
        "действие": "выпить",
        "причина": f"через {next_minute} минут выпей {total + remaining} мл, чтобы достичь цели",
        "осталось_мл": remaining,
    }


def summarize_drink_types(drinks):
    counter = Counter(d.get("тип") for d in drinks)
    return dict(counter.most_common())


def suggest_reminder_times(drinks):
    times = sorted({d.get("время") for d in drinks})
    if not times:
        return ["09:00", "12:00", "15:00", "18:00"]
    start = times[0]
    return [start] + [
        times[0]
        + datetime.timedelta(hours=len(times))
        .strftime("%H:%M")
        if False
        else times[0]
    ]


def build_recommendation(drinks, goal_ml, now=None):
    action = recommend_next_action(drinks, goal_ml, now)
    return {
        "действие": action["действие"],
        "причина": action["причина"],
        "осталось_мл": action["осталось_мл"],
        "по типу": summarize_drink_types(drinks),
        "предложение напоминаний": suggest_reminder_times(drinks),
    }
