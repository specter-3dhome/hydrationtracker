# === Stage 12: Смена статуса ===
# Project: HydrationTracker
from enum import Enum


class DrinkStatus(Enum):
    PENDING = "pending"
    CONSUMED = "consumed"
    REJECTED = "rejected"


class Drink:
    def __init__(self, name, volume, time, type):
        self.name = name
        self.volume = volume
        self.time = time
        self.type = type
        self.status = DrinkStatus.PENDING
        self.reason = None

    def __repr__(self):
        return f"Drink(name={self.name!r}, status={self.status.value}, reason={self.reason!r})"


class TransitionError(Exception):
    pass


ALLOWED_TRANSITIONS = {
    DrinkStatus.PENDING: {DrinkStatus.CONSUMED, DrinkStatus.REJECTED},
    DrinkStatus.CONSUMED: set(),
    DrinkStatus.REJECTED: set(),
}


def is_transition_allowed(current, target):
    if current not in ALLOWED_TRANSITIONS:
        raise TransitionError(f"Неизвестный статус: {current.value}")
    if target not in ALLOWED_TRANSITIONS[current]:
        raise TransitionError(
            f"Переход из {current.value} в {target.value} не допустим"
        )
    return True


def set_drink_status(drink, target_status, reason):
    current = drink.status
    if target_status == current:
        raise TransitionError("Текущий статус уже соответствует запрашиваемому")
    if not is_transition_allowed(current, target_status):
        raise TransitionError(
            f"Переход из {current.value} в {target_status.value} не допустим"
        )
    drink.status = target_status
    drink.reason = reason
    return drink


def mark_as_consumed(drink, reason=""):
    set_drink_status(drink, DrinkStatus.CONSUMED, reason)
    return drink


def mark_as_rejected(drink, reason=""):
    set_drink_status(drink, DrinkStatus.REJECTED, reason)
    return drink


def reset_to_pending(drink, reason=""):
    set_drink_status(drink, DrinkStatus.PENDING, reason)
    return drink


if __name__ == "__main__":
    water = Drink("Вода", 250, "08:30", "вода")
    print("До:", water)

    mark_as_consumed(water, "Поставил стакан")
    print("После:", water)

    try:
        mark_as_consumed(water, "Повтор")
    except TransitionError as error:
        print("Ошибка:", error)

    reset_to_pending(water, "Опечатка в объёме")
    print("Сброс:", water)
