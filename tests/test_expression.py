from ast_ import VInt, EIntegerLiteral, EAdd, VariableEnvironment


class TestEvaluation:
    def test_0(self):
        e = EIntegerLiteral(5)
        out = e.evaluate(VariableEnvironment())
        exp = VInt(5)
        assert out == exp

    def test_1(self):
        e = EAdd(EIntegerLiteral(2), EIntegerLiteral(3))
        out = e.evaluate(VariableEnvironment())
        exp = VInt(5)
        assert out == exp
