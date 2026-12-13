# === Stage 16: Топ записей ===
# Project: HydrationTracker
from typing import List, TypeVar

T = TypeVar("T")


def top_n(records: List[T], key: str, n: int = 5) -> List[T]:
    """Вернуть список из первых n записей, отсортированных по полю key.

    Сортировка стабильная: при равенстве ключей сохраняется исходный порядок.
    Если n отрицательный, возвращается пустой список.
    """
    if n <= 0:
        return []
    return sorted(records, key=lambda record: record.get(key), reverse=True)[:n]
