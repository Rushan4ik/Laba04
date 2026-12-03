import pytest

from algo_pack.generators.datasets import gen_random, gen_sorted, gen_reverse, gen_almost_sorted, gen_with_dublicates


def test_random_seed():
    assert gen_random(10, seed=42) == gen_random(10, seed=42)


def test_sorted():
    data = gen_sorted(100)

    assert data == sorted(data)


def test_reverse():
    data = gen_reverse(100)

    assert data == sorted(data, reverse=True)


def test_almost_sorted():
    data = gen_almost_sorted(100, times=0)

    assert data == sorted(data)


def test_duplicates():
    data = gen_with_dublicates(100)

    assert all(x in [-5, 2, 1, 10, 56] for x in data)


def test_negative_size():
    with pytest.raises(ValueError):
        gen_random(-1)

    with pytest.raises(ValueError):
        gen_sorted(-1)


def test_wrong_size_type():
    with pytest.raises(TypeError):
        gen_random("10")


@pytest.mark.parametrize("gen", [gen_random, gen_sorted, gen_reverse, gen_almost_sorted, gen_with_dublicates])
def test_reproducible_all(gen):
    assert gen(50, seed=7) == gen(50, seed=7)
    assert len(gen(50, seed=7)) == 50
    assert gen(0) == []


def test_almost_sorted_is_almost():
    data = gen_almost_sorted(200, times=3, seed=1)
    ref = sorted(data)
    assert data != ref
    assert sum(a != b for a, b in zip(data, ref)) <= 6

