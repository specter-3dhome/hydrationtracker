# === Stage 17: Текстовая гистограмма ===
# Project: HydrationTracker
from collections import Counter


def build_time_buckets(times, bucket_minutes=60):
    """Группирует список времени (строки 'HH:MM') по часам и считает их."""
    buckets = {hour: [] for hour in range(24)}
    for time_str in times:
        hour = time_str.split(":")[0]
        buckets[int(hour)].append(time_str)
    return buckets


def render_histogram(buckets, bar_char="#"):
    """Формирует текстовую гистограмму по часам дня."""
    lines = []
    for hour in range(24):
        values = buckets.get(hour, [])
        count = len(values)
        if count:
            lines.append(f"{hour:02d}:00 | {bar_char * count}")
    return "\n".join(lines)


def render_summary(times, bucket_minutes=60):
    """Выводит гистограмму и краткую статистику по времени."""
    if not times:
        return "Нет записей о времени.\n"
    buckets = build_time_buckets(times, bucket_minutes)
    counts = Counter()
    for hour in range(24):
        counts[hour] = len(buckets.get(hour, []))
    peak_hour = max(counts, key=counts.get)
    hist = render_histogram(buckets)
    return f"Гистограмма времени записей по часам:\n{hist}\n\nПик активности: {peak_hour:02d}:00"
