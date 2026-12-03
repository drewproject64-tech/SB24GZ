import math
import operator
import re
from decimal import Decimal, localcontext

# Only a single binary arithmetic operation; never evaluate user code.
NUMBER = r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)"
EXPRESSION = re.compile(rf"\s*({NUMBER})\s*([+*/xX×÷-])\s*({NUMBER})\s*")
OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul,
       "x": operator.mul, "X": operator.mul, "×": operator.mul,
       "/": operator.truediv, "÷": operator.truediv}

def format_number(value):
    return format(value, ".12g")

def calculate(text):
    if len(text) > 100:
        raise ValueError("Expression too long")
    match = EXPRESSION.fullmatch(text)
    if not match:
        raise ValueError("Use a single arithmetic operation")
    a, op, b = match.groups()
    with localcontext() as ctx:
        ctx.prec = 28
        a, b = Decimal(a), Decimal(b)
        if op in ("/", "÷") and b == 0:
            raise ValueError("Division by zero")
        return format_number(OPS[op](a, b))

def count_text(text):
    return len(text.split()), len(text), len(text.splitlines())

UNITS = {
    "mm": ("length", .001), "cm": ("length", .01), "m": ("length", 1),
    "km": ("length", 1000), "in": ("length", .0254), "ft": ("length", .3048),
    "mi": ("length", 1609.344),
    "mg": ("mass", .000001), "g": ("mass", .001), "kg": ("mass", 1),
    "lb": ("mass", .45359237), "oz": ("mass", .028349523125),
}
CONVERSION = re.compile(rf"\s*({NUMBER})\s*([a-zA-Z]+)\s+to\s+([a-zA-Z]+)\s*", re.I)

def convert(text):
    if len(text) > 100:
        raise ValueError("Input too long")
    match = CONVERSION.fullmatch(text)
    if not match:
        raise ValueError("Use: 5 km to m")
    amount, source, target = match.groups()
    value = float(amount)
    source, target = source.lower(), target.lower()
    if source in ("c", "f", "k") and target in ("c", "f", "k"):
        celsius = value if source == "c" else (value - 32) * 5 / 9 if source == "f" else value - 273.15
        if celsius < -273.15 - 1e-10:
            raise ValueError("Below absolute zero")
        result = celsius if target == "c" else celsius * 9 / 5 + 32 if target == "f" else celsius + 273.15
    elif source in UNITS and target in UNITS and UNITS[source][0] == UNITS[target][0]:
        result = value * UNITS[source][1] / UNITS[target][1]
    else:
        raise ValueError("Unsupported or incompatible units")
    if not math.isfinite(result):
        raise ValueError("Result too large")
    return f"{format_number(result)} {target}"
