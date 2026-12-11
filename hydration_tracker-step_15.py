# === Stage 15: Скользящее среднее ===
# Project: HydrationTracker
from statistics import mean


def sliding_average(values, window):
    """Вычисляет скользящее среднее по числовому показателю.

    values - последовательность числовых значений,
    window - размер скользящего окна (необходимо window >= 1).

    Возвращает список средних значений для каждого положения окна.
    """
    if window < 1:
        raise ValueError("Размер окна должен быть не меньше 1")

    result = []
    for i in range(len(values) - window + 1):
        chunk = values[i:i + window]
        result.append(mean(chunk))
    return result


class DrinkStats:
    """Работает со скользящим средним по числовому показателю напитка.

    Числовой показатель - это, например, объём выпитого напитка в миллилитрах.
    """

    def __init__(self, values):
        self.values = list(values)

    def get_sliding_average(self, window):
        """Получает скользящее среднее по объёму напитка."""
        return sliding_average(self.values, window)

    def get_max_average(self, window):
        """Получает максимальное скользящее среднее за выбранный период."""
        averages = self.get_sliding_average(window)
        return max(averages) if averages else 0.0

    def get_min_average(self, window):
        """Получает минимальное скользящее среднее за выбранный период."""
        averages = self.get_sliding_average(window)
        return min(averages) if averages else 0.0


if __name__ == "__main__":
    volumes = [150, 200, 250, 300, 280, 320, 350]
    stats = DrinkStats(volumes)
    print(stats.get_sliding_average(3))
    print(stats.get_max_average(3))
    print(stats.get_min_average(3))
