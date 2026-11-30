# === Stage 10: Постраничный вывод ===
# Project: HydrationTracker
"""Пагинация списка напитков: вычисление страниц и извлечение записей."""

from typing import List, Tuple


def total_pages(count: int, page_size: int) -> int:
    """Определяет количество страниц для заданного числа записей.

    При page_size <= 0 возвращает 0, чтобы не делить на ноль в вызывающем коде.
    """
    if page_size <= 0:
        return 0
    return (count + page_size - 1) // page_size


def page_bounds(page: int, page_size: int) -> Tuple[int, int]:
    """Возвращает кортеж (start, end) для среза на странице.

    Страницы нумеруются с 1. end не включается, поэтому для пустого списка
    возвращаются (0, 0).
    """
    if page < 1 or page_size <= 0:
        return (0, 0)
    start = (page - 1) * page_size
    end = start + page_size
    return (start, end)


def paginate(beverages: List[dict], page: int = 1, page_size: int = 10) -> Tuple[List[dict], int]:
    """Извлекает запрошенную страницу из списка напитков.

    Возвращает кортеж (items, total_pages), где items — список записей текущей
    страницы, а total_pages — общее число страниц для всего списка.
    """
    total_pages_count = total_pages(len(beverages), page_size)
    start, end = page_bounds(page, page_size)
    items = beverages[start:end]
    return (items, total_pages_count)


def build_links(beverages: List[dict], page: int = 1, page_size: int = 10) -> List[str]:
    """Строит список строк навигации по страницам.

    Каждая строка имеет вид 'page_num' для доступных страниц и '...' для
    пропущенных диапазонов, что упрощает отрисовку пагинации в интерфейсе.
    """
    total_pages_count = total_pages(len(beverages), page_size)
    if total_pages_count <= 1:
        return []

    links = []
    for number in range(1, total_pages_count + 1):
        if number == page or number <= 1 or number >= total_pages_count:
            links.append(str(number))
        elif number > page + 2:
            links.append('...')
        elif number < page - 2:
            links.append('...')
    return links
