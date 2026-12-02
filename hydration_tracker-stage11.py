# === Stage 11: Статусы записей ===
# Project: HydrationTracker
"""Статусы жизненного цикла напитка и допустимые переходы между ними."""


class DrinkStatus:
    """Перечисление статусов напитка."""

    PENDING = "pending"
    LOGGED = "logged"
    ARCHIVED = "archived"

    ALL = (PENDING, LOGGED, ARCHIVED)


def allowed_transitions(status):
    """Возвращает список допустимых следующих статусов для данного."""
    if status == DrinkStatus.PENDING:
        return [DrinkStatus.LOGGED, DrinkStatus.ARCHIVED]
    if status == DrinkStatus.LOGGED:
        return [DrinkStatus.ARCHIVED]
    if status == DrinkStatus.ARCHIVED:
        return []
    return []


def can_transition(current, target):
    """Проверяет, возможен ли переход из current в target."""
    return target in allowed_transitions(current)


def next_status(current):
    """Возвращает первый допустимый следующий статус или None."""
    return allowed_transitions(current)[0] if allowed_transitions(current) else None


def apply_transition(drink, target):
    """Применяет переход к напитку, если он допустим. Возвращает новый статус."""
    if can_transition(drink.status, target):
        drink.status = target
        return drink.status
    return drink.status
