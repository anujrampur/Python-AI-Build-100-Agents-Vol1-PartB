import ast
import math
import operator

_ALLOWED_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos}
_LIMIT = 1e100

def safe_calculate(expression: str):
    """Evaluate basic numeric arithmetic from a restricted AST, not arbitrary Python."""
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Expression must be a non-empty string.")
    if len(expression) > 200:
        raise ValueError("Expression is too long.")
    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, ValueError) as exc:
        raise ValueError("Invalid arithmetic expression.") from exc
    def walk(node):
        if isinstance(node, ast.Expression): return walk(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            if abs(node.value) > _LIMIT: raise ValueError("Numeric value is too large.")
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPS:
            left, right = walk(node.left), walk(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 10: raise ValueError("Exponent magnitude must be <= 10.")
            value = _ALLOWED_OPS[type(node.op)](left, right)
            if isinstance(value, complex) or not math.isfinite(value) or abs(value) > _LIMIT: raise ValueError("Result is outside the supported numeric range.")
            return value
        if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPS:
            value = _ALLOWED_OPS[type(node.op)](walk(node.operand))
            if not math.isfinite(value) or abs(value) > _LIMIT: raise ValueError("Result is outside the supported numeric range.")
            return value
        raise ValueError("Only basic numeric arithmetic is allowed.")
    return walk(tree)
