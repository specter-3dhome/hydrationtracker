# === Stage 20: Ключевые метрики ===
# Project: HydrationTracker
from datetime import datetime


def calculate_daily_stats(records):
    total_volume = 0
    total_drinks = 0
    volume_by_type = {}
    volume_by_hour = {}
    first_time = None
    last_time = None

    for record in records:
        volume = float(record["volume"])
        record_type = record["type"]
        hour = record["time"].hour

        total_volume += volume
        total_drinks += 1

        volume_by_type[record_type] = volume_by_type.get(record_type, 0) + volume

        bucket = f"{hour:02d}:00"
        volume_by_hour[bucket] = volume_by_hour.get(bucket, 0) + volume

        record_time = record["time"]
        if first_time is None or record_time < first_time:
            first_time = record_time
        if last_time is None or record_time > last_time:
            last_time = record_time

    return {
        "total_volume": total_volume,
        "total_drinks": total_drinks,
        "volume_by_type": volume_by_type,
        "volume_by_hour": volume_by_hour,
        "first_time": first_time,
        "last_time": last_time,
    }


def format_volume(value):
    return f"{value:.0f} мл" if value == int(value) else f"{value:.1f} мл"


def print_daily_stats(stats, goal):
    if stats["total_drinks"] == 0:
        print("Записей за день пока нет. Начните пить воду!")
        return

    print("=" * 40)
    print("ИТОГИ ЗА ДЕНЬ")
    print("=" * 40)
    print(f"Напитков: {stats['total_drinks']}")
    print(f"Общий объём: {format_volume(stats['total_volume'])}")

    if goal:
        completed = min(1, stats["total_volume"] / goal)
        bar_length = 20
        filled = int(completed * bar_length)
        bar = "#" * filled + "-" * (bar_length - filled)
        percent = int(completed * 100)
        print(f"Цель {format_volume(goal)}: [{bar}] {percent}%")

    if stats["first_time"] and stats["last_time"]:
        print(f"Первый глоток: {stats['first_time'].strftime('%H:%M')}")
        print(f"Последний глоток: {stats['last_time'].strftime('%H:%M')}")

    if stats["volume_by_type"]:
        print("\nПо типу напитков:")
        for drink_type, volume in sorted(stats["volume_by_type"].items()):
            print(f"  {drink_type}: {format_volume(volume)}")

    if stats["volume_by_hour"]:
        print("\nПо часам:")
        for hour, volume in sorted(stats["volume_by_hour"].items()):
            print(f"  {hour}: {format_volume(volume)}")

    print("=" * 40)
