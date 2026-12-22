# === Stage 19: Прогноз сроков ===
# Project: HydrationTracker
from datetime import datetime, timedelta


def parse_time_to_seconds(value):
    if isinstance(value, (int, float)):
        return int(value)
    parts = str(value).split(":")
    hours = int(parts[0])
    minutes = int(parts[1]) if len(parts) > 1 else 0
    seconds = int(parts[2]) if len(parts) > 2 else 0
    return hours * 3600 + minutes * 60 + seconds


def format_time_from_seconds(total_seconds):
    total_seconds = int(total_seconds)
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def median_of_values(values):
    if not values:
        return 0
    sorted_values = sorted(values)
    middle = len(sorted_values) // 2
    if len(sorted_values) % 2 == 0:
        return (sorted_values[middle - 1] + sorted_values[middle]) / 2
    return sorted_values[middle]


def forecast_intervals(intervals_seconds):
    if not intervals_seconds:
        return 0
    return int(median_of_values(intervals_seconds))


def forecast_next_drink_time(reference_time, previous_intervals_seconds):
    interval_seconds = forecast_intervals(previous_intervals_seconds)
    next_time = reference_time + timedelta(seconds=interval_seconds)
    return next_time


def forecast_next_drink_timestamp(reference_datetime, previous_intervals_seconds):
    next_time = forecast_next_drink_time(reference_datetime, previous_intervals_seconds)
    return next_time.timestamp()
