import pytest
from algo_pack.algorithms.gcd import gcd_recursive, gcd_iterative

def test_gcd_recursive():
    assert gcd_recursive(12, 8) == 4
    assert gcd_recursive(-15, 5) == 5
    assert gcd_recursive(15, -5) == 5
    assert gcd_recursive(0, 10) == 10

def test_gcd_iterative():
    assert gcd_iterative(12, 8) == 4
    assert gcd_iterative(-15, 5) == 5
    assert gcd_iterative(15, -1) == 1
    assert gcd_iterative(0, 100) == 100

@pytest.mark.parametrize("a, b", [
    ("10", 5),
    (10.5, 5),
    (10, "5"),
    (True, 5),
])
def test_gcd_wrong_type(a, b):
    with pytest.raises(TypeError):
        gcd_recursive(a, b)

    with pytest.raises(TypeError):
        gcd_iterative(a, b)



