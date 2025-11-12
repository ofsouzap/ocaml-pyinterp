from .ast_ import Expression, Value, VariableEnvironment
from .parser import Parser


class Interpreter:
    def __init__(self):
        self.parser = Parser()

    def interpret_expression_from_string(self, source: str) -> None:
        expression = self.parser.parse_expression(source)
        print(expression.evaluate(VariableEnvironment()).to_string())
