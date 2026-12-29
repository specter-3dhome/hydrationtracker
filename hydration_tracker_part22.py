# === Stage 22: Что требует внимания ===
# Project: HydrationTracker
from datetime import datetime


class AttentionSummary:
    def __init__(self):
        self.overdue = []
        self.stuck = []
        self.incomplete = []

    def add_overdue(self, record, limit_minutes=60):
        if record.time and not record.done:
            age = datetime.now() - record.time
            if age.total_seconds() / 60 > limit_minutes:
                self.overdue.append(record)

    def add_stuck(self, record, stuck_minutes=15):
        if record.time and record.done:
            age = datetime.now() - record.time
            if age.total_seconds() / 60 <= stuck_minutes:
                self.stuck.append(record)

    def add_incomplete(self, record):
        if not record.done:
            self.incomplete.append(record)

    def needs_attention(self):
        return bool(self.overdue or self.stuck or self.incomplete)

    def report(self):
        lines = []
        if self.overdue:
            lines.append("Просрочено:")
            for record in self.overdue:
                lines.append(f"  - {record.name} ({record.volume} мл)")
        if self.stuck:
            lines.append("Застряло:")
            for record in self.stuck:
                lines.append(f"  - {record.name} ({record.volume} мл)")
        if self.incomplete:
            lines.append("Неполные:")
            for record in self.incomplete:
                lines.append(f"  - {record.name} ({record.volume} мл)")
        if not lines:
            lines.append("Всё в порядке!")
        return "\n".join(lines)


class Drink:
    def __init__(self, name, volume):
        self.name = name
        self.volume = volume
        self.time = None
        self.done = False


class Record:
    def __init__(self, drink, time=None, done=False):
        self.drink = drink
        self.time = time
        self.done = done

    @property
    def name(self):
        return self.drink.name

    @property
    def volume(self):
        return self.drink.volume
