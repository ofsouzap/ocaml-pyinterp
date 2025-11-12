from ast_ import VInt


def test_vint_equality():
    v1 = VInt(10)
    v2 = VInt(10)
    v3 = VInt(20)
    assert v1 == v2
    assert v1 != v3
