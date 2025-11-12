from typing import List, Dict
from abc import ABC, abstractmethod
from copy import deepcopy


class Value(ABC):
    @abstractmethod
    def __repr__(self) -> str:
        pass

    @abstractmethod
    def to_string(self) -> str:
        pass


class VUnit(Value):
    def __eq__(self, value: object) -> bool:
        return isinstance(value, VUnit)

    def __repr__(self) -> str:
        return "VUnit()"

    def to_string(self) -> str:
        return "()"


class VInt(Value):
    def __init__(self, value: int):
        self._value = value

    @property
    def value(self) -> int:
        return self._value

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, VInt):
            return False
        else:
            return self.value == value.value

    def __repr__(self) -> str:
        return f"VInt({self.value})"

    def to_string(self) -> str:
        return str(self.value)


class VClosure(Value):
    def __init__(
        self,
        parameter_names: List[str],
        environment: "VariableEnvironment",
        body: str,
    ):
        self._arity = len(parameter_names)
        self._parameter_names = parameter_names
        self._environment = environment
        self._body = body

    @property
    def arity(self) -> int:
        return self._arity

    @property
    def parameter_names(self) -> List[str]:
        return self._parameter_names

    @property
    def environment(self) -> "VariableEnvironment":
        return self._environment

    @property
    def body(self) -> str:
        return self._body

    def __eq__(self, _) -> bool:
        raise NotImplementedError("Cannot compare closures for equality")

    def __repr__(self) -> str:
        return f"VClosure(params={self.parameter_names}, ..., body={self.body})"

    def to_string(self) -> str:
        return "<closure>"


class UnboundVariableError(Exception):
    def __init__(self, variable_name: str, *args, **kwargs):
        super().__init__(f"Variable '{variable_name}' is unbound.", *args, **kwargs)
        self.variable_name = variable_name


class VariableAlreadyExistsError(Exception):
    def __init__(self, variable_name: str, *args, **kwargs):
        super().__init__(f"Variable '{variable_name}' already exists.", *args, **kwargs)
        self.variable_name = variable_name


class VariableEnvironment:
    def __init__(self):
        self._variables: Dict[str, Value] = {}

    def deepcopy(self) -> "VariableEnvironment":
        return deepcopy(self)

    def add_or_overwrite(self, name: str, value: Value):
        self._variables[name] = value

    def add_or_overwrite_multi(self, names: List[str], values: List[Value]):
        for name, value in zip(names, values):
            self.add_or_overwrite(name, value)

    def lookup(self, name: str) -> Value:
        if name not in self._variables:
            raise UnboundVariableError(name)
        else:
            return self._variables[name]


class Expression(ABC):
    @abstractmethod
    def to_string(self) -> str:
        pass

    @abstractmethod
    def evaluate(self, variable_environment: VariableEnvironment) -> Value:
        pass


class EIntegerLiteral(Expression):
    def __init__(self, value: int):
        self._value = value

    @property
    def value(self) -> int:
        return self._value

    def to_string(self) -> str:
        return str(self.value)

    def evaluate(self, variable_environment: VariableEnvironment) -> Value:
        return VInt(self._value)


class EAdd(Expression):
    def __init__(self, left: Expression, right: Expression):
        self._left = left
        self._right = right

    def to_string(self) -> str:
        return f"({self._left.to_string()}) + ({self._right.to_string()})"

    def evaluate(self, variable_environment: VariableEnvironment) -> Value:
        left_value = self._left.evaluate(variable_environment)
        right_value = self._right.evaluate(variable_environment)

        if not isinstance(left_value, VInt) or not isinstance(right_value, VInt):
            raise TypeError("Both operands of addition must be integers")
        else:
            return VInt(left_value.value + right_value.value)


class EPrintInt(Expression):
    def __init__(self, expr: Expression):
        self._expr = expr

    def to_string(self) -> str:
        return f"print_int({self._expr.to_string()})"

    def evaluate(self, variable_environment: VariableEnvironment) -> Value:
        value = self._expr.evaluate(variable_environment)

        if not isinstance(value, VInt):
            raise TypeError("Argument to print_int must be an integer")
        else:
            print(value.value)
            return VUnit()
