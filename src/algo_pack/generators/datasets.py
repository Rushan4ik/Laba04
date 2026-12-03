import random
from algo_pack.algorithms import sorting

def gen_random(size: int, seed = None) -> list[int]:
    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер массива должен быть неотрицательным")
    rnd = random.Random(seed)
    return [rnd.randint(-1000, 1000) for _ in range(size)]

def gen_sorted(size: int, seed = None) -> list[int]:
    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер массива должен быть неотрицательным")
    rnd = random.Random(seed)
    return sorting.merge_sort([rnd.randint(-1000, 1000) for _ in range(size)])

def gen_reverse(size: int, seed = None) -> list[int]:
    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер массива должен быть неотрицательным")
    rnd = random.Random(seed)
    return sorting.merge_sort([rnd.randint(-1000, 1000) for _ in range(size)])[::-1]

def gen_almost_sorted(size: int, times: int = 0, seed: int | None = None) -> list[int]:
    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер массива должен быть неотрицательным")
    if type(times) is not int:
        raise TypeError("Количество перестановок должно быть целым числом")
    if times < 0:
        raise ValueError("Количество перестановок должно быть неотрицательным")
    rnd = random.Random(seed)
    arr = sorting.merge_sort([rnd.randint(-1000, 1000) for _ in range(size)])
    if times is None:
        times = size // 20
    if size >= 2:
        for _ in range(times):
            i = rnd.randrange(size - 1)
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
    return arr

def gen_with_dublicates(size: int, seed: int | None = None):
    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер массива должен быть неотрицательным")
    rnd = random.Random(seed)
    nums = [-5, 2, 1, 10, 56]
    return [rnd.choice(nums) for _ in range(size)]



