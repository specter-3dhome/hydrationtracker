# === Stage 18: Выполнение цели ===
# Project: HydrationTracker
from datetime import datetime


def parse_record(raw):
    parts = raw.split("|")
    name = parts[0].strip()
    volume = float(parts[1])
    time = parts[2].strip()
    drink_type = parts[3].strip()
    return DrinkRecord(name, volume, time, drink_type)


class DrinkRecord:
    def __init__(self, name, volume, time, drink_type):
        self.name = name
        self.volume = volume
        self.time = time
        self.drink_type = drink_type

    @property
    def day(self):
        return self.time.split(" ")[0]

    def __repr__(self):
        return f"DrinkRecord({self.name}, {self.volume}, {self.time}, {self.drink_type})"


def group_by_week(records, target_date):
    week = (target_date.year, target_date.isocalendar()[1])
    result = {}
    for record in records:
        day = datetime.strptime(record.day, "%Y-%m-%d")
        current_week = (day.year, day.isocalendar()[1])
        if current_week == week:
            result.setdefault(record.day, []).append(record)
    return result


def weekly_totals(records, target_date):
    grouped = group_by_week(records, target_date)
    totals = {}
    for day, entries in grouped.items():
        totals[day] = sum(entry.volume for entry in entries)
    return totals


def goal_progress(records, goal, target_date):
    totals = weekly_totals(records, target_date)
    latest_day = max(totals) if totals else target_date.strftime("%Y-%m-%d")
    today_total = totals.get(latest_day, 0.0)
    percent = round(today_total / goal * 100, 1)
    return latest_day, today_total, goal, percent
