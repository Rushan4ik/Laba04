"""
Реализация алгоритмов сортировки
Функции принимают список, возвращают отсортированный массив, не изменяя исходный
"""
from typing import Any, Callable

def build_ok_key(key: Callable[[Any], Any] | str | int | None) -> Callable[[Any], Any]:
    """Превращает None, строку, индекс или функцию в единую функцию для извлечения ключа"""
    if key is None:
        return lambda x: x
    elif isinstance(key, (str, int)):
        return lambda x: x[key]
    elif callable(key):
        return key
    raise TypeError("Параметр key должен быть функцией, строкой, целым числом или None")


def bubble_sort(arr: list[Any], key: Callable[[Any], Any] | str | int | None = None, reverse: bool = False) -> list[Any]:
    """Сортирует элементы пузырьковым методом"""
    n: int = len(arr)
    res: list[Any] = list(arr)
    func_key = build_ok_key(key)

    if not isinstance(arr, list):
            raise TypeError("На вход должен подаваться список")
    if len(arr) == 0:
        return []

    for i in range(n):
        swap = False
        for j in range(0, n - 1 - i):
            if not reverse:
                try:
                    if func_key(res[j]) > func_key(res[j+1]):
                        res[j], res[j+1] = res[j+1], res[j]
                        swap = True
                except TypeError as err:
                    raise TypeError("Несравниваемые типы данных") from err
            else:
                try:
                    if func_key(res[j]) < func_key(res[j+1]):
                        res[j], res[j+1] = res[j+1], res[j]
                        swap = True
                except TypeError as err:
                    raise TypeError("Несравниваемые типы данных") from err
        if not swap: break
    return res

def merge_sort(arr: list[Any], key: Callable[[Any], Any] | str | int | None = None, reverse: bool = False) -> list[Any]:
    """Сортирует элементы слиянием без изменения исходного списка."""
    key_func = build_ok_key(key)
    if not isinstance(arr, list):
        raise TypeError("На вход должен подаваться список")
    if len(arr) == 0:
        return []

    def sort(sub_arr: list[Any]) -> list[Any]:
        if len(sub_arr) <= 1:
            return list(sub_arr)
        mid = len(sub_arr) // 2
        return merge(sort(sub_arr[:mid]), sort(sub_arr[mid:]))

    def merge(left: list[Any], right: list[Any]) -> list[Any]:
        res: list[Any] = []
        i = j = 0

        while i < len(left) and j < len(right):
            if not reverse:
                try:
                    if key_func(left[i]) <= key_func(right[j]):
                        res.append(left[i])
                        i += 1
                    else:
                        res.append(right[j])
                        j += 1
                except TypeError as err:
                    raise TypeError("Несравниваемые типы данных") from err
            else:
                try:
                    if key_func(left[i]) >= key_func(right[j]):
                        res.append(left[i])
                        i += 1
                    else:
                        res.append(right[j])
                        j += 1
                except TypeError as err:
                    raise TypeError("Несравниваемые типы данных") from err
            

        res.extend(left[i:])
        res.extend(right[j:])
        return res

    return sort(arr)


