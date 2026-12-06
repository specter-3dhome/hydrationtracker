# === Stage 13: Просмотр истории ===
# Project: HydrationTracker
def format_drink_history(record: dict) -> str:
    """Форматирует запись «напиток» в компактное строковое представление.

    Ожидается словарь записи с ключами:
    name  - название напитка,
    volume - объём (в миллилитрах или граммах),
    time  - время употребления (строка),
    type  - тип напитка.

    Возвращает строку вида «09:30 Яблоко 150 мл (сок)».
    """
    if not record:
        return ""

    name = record.get("name", "Напиток")
    volume = record.get("volume", 0)
    time = record.get("time", "")
    drink_type = record.get("type", "")

    volume_str = f"{volume} мл" if volume else "0 мл"
    type_str = f" ({drink_type})" if drink_type else ""

    return f"{time} {name} {volume_str}{type_str}"


def format_drink_history_list(records: list) -> str:
    """Форматирует список записей в компактный многострочный текст."""
    if not records:
        return "История пуста."

    lines = [format_drink_history(record) for record in records]
    return "\n".join(lines)


def extract_drink_history(record: dict) -> tuple:
    """Извлекает ключевые поля записи для компактного отображения.

    Возвращает кортеж (name, volume, time, type),
    используя значения по умолчанию, если поля отсутствуют.
    """
    return (
        record.get("name", "Напиток"),
        record.get("volume", 0),
        record.get("time", ""),
        record.get("type", ""),
    )


if __name__ == "__main__":
    sample_records = [
        {
            "name": "Чай",
            "volume": 200,
            "time": "08:15",
            "type": "горячий",
        },
        {
            "name": "Яблоко",
            "volume": 150,
            "time": "09:30",
            "type": "сок",
        },
        {
            "name": "Вода",
            "volume": 500,
            "time": "12:00",
            "type": "чистая",
        },
    ]

    print(format_drink_history(sample_records[1]))
    print()
    print(format_drink_history_list(sample_records))
