# === Stage 21: Взвешенный рейтинг ===
# Project: HydrationTracker
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, Sequence, Tuple


@dataclass(frozen=True)
class RatingWeights:
    """Настраиваемые веса для показателей напитка.

    Веса должны быть неотрицательными; сумма не нормируется автоматически,
    поэтому результат интерпретируется как взвешенная сумма, а не доля.
    """

    volume: float = 0.5
    temperature: float = 0.3
    freshness: float = 0.2

    def __post_init__(self) -> None:
        for key, value in self.__dict__.items():
            if value < 0:
                raise ValueError(f"Вес '{key}' не может быть отрицательным")

    def total(self) -> float:
        return sum(self.__dict__.values())


@dataclass(frozen=True)
class Score:
    """Разложенный результат рейтинга напитка."""

    raw: float
    weights: Sequence[float]
    normalized: float = field(init=False)

    def __post_init__(self) -> None:
        total = sum(self.weights)
        if total > 0:
            object.__setattr__(self, "normalized", self.raw / total)
        else:
            object.__setattr__(self, "normalized", self.raw)


def _score_single(value: float, weight: float) -> float:
    return value * weight


def _aggregate(scores: Iterable[Tuple[str, float, float]]) -> float:
    return sum(s for _, _, s in scores)


def _clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def _normalize(value: float, minimum: float, maximum: float) -> float:
    if maximum <= minimum:
        return value
    return (value - minimum) / (maximum - minimum)


def _score_volume(volume_ml: float, minimum: float = 0.0, maximum: float = 1000.0) -> float:
    return _clamp(_normalize(volume_ml, minimum, maximum) * 100.0)


def _score_temperature(temperature_c: float, minimum: float = 0.0, maximum: float = 100.0) -> float:
    return _clamp(_normalize(temperature_c, minimum, maximum) * 100.0)


def _score_freshness(freshness: float, minimum: float = 0.0, maximum: float = 100.0) -> float:
    return _clamp(_normalize(freshness, minimum, maximum) * 100.0)


def _build_scores(weights: RatingWeights, drink: dict) -> Tuple[str, float, float]:
    volume = drink.get("volume", 0.0)
    temperature = drink.get("temperature", 0.0)
    freshness = drink.get("freshness", 0.0)

    return (
        ("volume", _score_volume(volume), _score_single(weights.volume, _score_volume(volume))),
        ("temperature", _score_temperature(temperature), _score_single(weights.temperature, _score_temperature(temperature))),
        ("freshness", _score_freshness(freshness), _score_single(weights.freshness, _score_freshness(freshness))),
    )


def rank_drink(weights: RatingWeights, drink: dict) -> Score:
    """Ранжирует напиток по взвешенной сумме показателей.

    drink должен содержать ключи volume, temperature, freshness.
    Возвращает объект Score с полями raw и normalized.
    """
    raw = _aggregate(_build_scores(weights, drink))
    return Score(raw=raw, weights=weights.total())


def rank_many(drinks: Sequence[dict], weights: RatingWeights) -> list[Score]:
    """Ранжирует несколько напитков по убыванию raw-оценки."""
    return sorted((rank_drink(weights, drink) for drink in drinks), key=lambda score: score.raw, reverse=True)


def build_report(drinks: Sequence[dict], weights: RatingWeights) -> str:
    """Формирует текстовый отчёт о рейтинге напитков."""
    total = weights.total()
    lines: list[str] = []
    lines.append(f"Рейтинг напитков (сумма весов: {total:.2f})")
    lines.append("-" * 40)

    for position, score in enumerate(rank_many(drinks, weights), start=1):
        raw = _clamp(score.raw, 0.0, 100.0)
        lines.append(
            f"{position}. raw={raw:.1f} norm={_clamp(score.normalized, 0.0, 1.0):.2f}"
        )

    return "\n".join(lines)


def normalize_weights(weights: RatingWeights) -> RatingWeights:
    """Нормирует веса так, чтобы их сумма стала равна единице."""
    total = weights.total()
    if total <= 0:
        raise ValueError("Сумма весов не может быть нулевой или отрицательной")
    return RatingWeights(**{key: value / total for key, value in weights.__dict__.items()})
