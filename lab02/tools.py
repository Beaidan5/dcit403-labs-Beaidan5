import ast
import requests


def _evaluate(node):
    match node:
        case ast.Constant(value=int() | float() as number):
            return number
        case ast.UnaryOp(op=ast.USub(), operand=inner):
            return -_evaluate(inner)
        case ast.BinOp(left=left, op=ast.Add(), right=right):
            return _evaluate(left) + _evaluate(right)
        case ast.BinOp(left=left, op=ast.Sub(), right=right):
            return _evaluate(left) - _evaluate(right)
        case ast.BinOp(left=left, op=ast.Mult(), right=right):
            return _evaluate(left) * _evaluate(right)
        case ast.BinOp(left=left, op=ast.Div(), right=right):
            return _evaluate(left) / _evaluate(right)
    raise ValueError(f"not allowed: {type(node).__name__}")


def calculator(expression: str) -> str:
    try:
        cleaned = expression.replace(",", "").strip()
        return str(_evaluate(ast.parse(cleaned, mode="eval").body))
    except Exception as problem:
        return f"Error: {problem}"


def wiki_lookup(title: str) -> str:
    url = "https://en.wikipedia.org/api/rest_v1/page/summary/" + title.strip().replace(" ", "_")
    try:
        page = requests.get(url, headers={"User-Agent": "dcit403-lab2"}, timeout=10)
    except requests.RequestException as problem:
        return f"Error: Wikipedia could not be reached ({problem})."
    if page.status_code != 200:
        return f"No Wikipedia page found for '{title}'."
    return page.json().get("extract", "")[:800]


if __name__ == "__main__":
    for expr in ["4*185 + 3*95", "1,200 - 1025", "-7 + 2", "open('secret.txt')"]:
        print(f"{expr!r:30} -> {calculator(expr)}")
    print(wiki_lookup("Western North Region")[:150])
    print(wiki_lookup("Imaginary Market Board 4521"))