from algo_pack.algorithms.sorting import bubble_sort, merge_sort
from algo_pack.generators.datasets import gen_random, gen_sorted, gen_reverse, gen_almost_sorted, gen_with_dublicates

EXPECTED = {
    "bubble_sort": "O(n^2), лучший случай O(n)",
    "merge_sort": "O(n log n)",
}

FIELDS = [
    "Алгоритм",
    "Тип данных",
    "Размер",
    "Повторы",
    "Среднее (мс)",
    "Медиана (мс)",
    "Мин (мс)",
]

ALGORITHMS = {
    "bubble_sort": bubble_sort,
    "merge_sort": merge_sort,
}

GENERATORS = {
    "random": gen_random,
    "sorted": gen_sorted,
    "reverse": gen_reverse,
    "almost_sorted": gen_almost_sorted,
    "duplicates": gen_with_dublicates,
}