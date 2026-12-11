from typing import Iterable, TypeVar

T = TypeVar("T")


def to_str(ids: Iterable[T]) -> list[str]:
    return [str(i) for i in ids]


def to_int(ids: Iterable[T]) -> list[int]:
    return [int(i) for i in ids]
