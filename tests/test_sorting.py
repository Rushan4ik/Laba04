import pytest
from algo_pack.algorithms.sorting import bubble_sort, merge_sort

@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_empty_list(sort_func):
    assert sort_func([]) == []

@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_one_element(sort_func):
    assert sort_func([5]) == [5]

@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_sorted_list(sort_func):
    assert sort_func([1, 2, 3, 4]) == [1, 2, 3, 4]

@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_reverse_list(sort_func):
    assert sort_func([4, 3, 2, 1]) == [1, 2, 3, 4]

@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_duplicates(sort_func):
    assert sort_func([3, 1, 2, 1, 3]) == [1, 1, 2, 3, 3]

@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_reverse_argument(sort_func):
    assert sort_func([1, 3, 2], reverse=True) == [3, 2, 1]

@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_original_list_not_changed(sort_func):
    data = [3, 1, 2]
    sort_func(data)

    assert data == [3, 1, 2]

@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_wrong_type(sort_func):
    with pytest.raises(TypeError):
        sort_func("123")

    with pytest.raises(TypeError):
        sort_func(123)


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_key(sort_func):
    data = [("Иван", 18), ("Пётр", 20), ("Анна", 16)]

    result = sort_func(data, key=lambda x: x[1])

    assert result == [
        ("Анна", 16),
        ("Иван", 18),
        ("Пётр", 20)
    ]


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_stability(sort_func):
    data = [
        ("Иван", 18),
        ("Пётр", 20),
        ("Анна", 18),
    ]

    result = sort_func(data, key=lambda x: x[1])

    assert result == [
        ("Иван", 18),
        ("Анна", 18),
        ("Пётр", 20)
    ]


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_negative_numbers(sort_func):
    assert sort_func([3, -1, -7, 0, -1]) == [-7, -1, -1, 0, 3]


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_stability_reverse(sort_func):
    data = [("a", 1), ("b", 2), ("c", 1), ("d", 2)]
    assert sort_func(data, key=lambda x: x[1], reverse=True) == [("b", 2), ("d", 2), ("a", 1), ("c", 1)]


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_matches_builtin_random(sort_func):
    import random
    rnd = random.Random(0)
    data = [rnd.randint(-50, 50) for _ in range(300)]
    assert sort_func(data) == sorted(data)


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_mixed_types(sort_func):
    with pytest.raises(TypeError):
        sort_func([1, "a", 2])

