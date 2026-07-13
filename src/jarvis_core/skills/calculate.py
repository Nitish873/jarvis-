from __future__ import annotations

import ast
import operator

from jarvis_core.skills import Skill, starts_with


_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate_skill() -> Skill:
    return Skill(
        name="calculate",
        description="Evaluate a basic arithmetic expression.",
        matches=starts_with("calculate ", "calc "),
        handle=_calculate,
    )


def _calculate(message: str, _assistant: object) -> str:
    expression = message.removeprefix("calculate ").removeprefix("calc ").strip()
    if not expression:
        return "Give me an expression to calculate."

    try:
        result = _eval_expression(ast.parse(expression, mode="eval").body)
    except Exception:
        return "I can only calculate simple arithmetic expressions."

    return f"{expression} = {result}"


def _eval_expression(node: ast.AST) -> float:
    if isinstance(node, ast.Constant) and isinstance(node.value, int | float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](
            _eval_expression(node.left),
            _eval_expression(node.right),
        )
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_eval_expression(node.operand))
    raise ValueError("unsupported expression")

