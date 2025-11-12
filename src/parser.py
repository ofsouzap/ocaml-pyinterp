from lark import Lark, Transformer

from .ast_ import Expression, EIntegerLiteral, EAdd, EPrintInt


GRAMMAR = r"""
?start: expr

?expr: "(" expr ")"
     | expr "+" expr -> add
     | NUMBER        -> number
     | "print_int" expr -> print_int

%import common.NUMBER

%import common.WS
%ignore WS

%import common.CNAME -> IDENT
LNAME: /[a-z_][a-zA-Z0-9_]*/
UNAME: /[A-Z][a-zA-Z0-9_]*/
"""


class ParseTreeTransformer(Transformer):
    def number(self, items):
        match items:
            case [v]:
                return EIntegerLiteral(int(v))
            case _:
                raise ValueError("Invalid number node")

    def add(self, items):
        match items:
            case [x, y]:
                return EAdd(x, y)
            case _:
                raise ValueError("Invalid add node")

    def print_int(self, items):
        match items:
            case [expr]:
                return EPrintInt(expr)
            case _:
                raise ValueError("Invalid print_int node")


class Parser:
    def __init__(self):
        self.parser = Lark(GRAMMAR, start="start")
        self.transformer = ParseTreeTransformer()

    def parse_expression(self, source: str) -> Expression:
        tree = self.parser.parse(source)
        return self.transformer.transform(tree)
