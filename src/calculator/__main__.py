"""Command-line interface for the calculator package.

Usage:
    python -m calculator <operation> [args...]

Operations map to the functions in :mod:`calculator.calculator`.
"""

from __future__ import annotations

import argparse
import sys
from typing import Callable

from calculator.calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    average,
    is_even,
    factorial,
    square_root,
)


NumberFunc = Callable[..., object]


def _parse_number(value: str) -> float | int:
    """Parse a CLI numeric argument.

    Accepts integers or floats. Rejects non-numeric inputs with a clear
    argparse error.
    """

    try:
        if value.strip().lower().startswith("0x"):
            # Not advertised in docs, but makes it a bit more permissive.
            return int(value, 16)
        # Prefer int when possible.
        i = int(value)
        return i
    except ValueError:
        try:
            return float(value)
        except ValueError as e:
            raise argparse.ArgumentTypeError(f"invalid number: {value!r}") from e


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="calc", add_help=True)
    subparsers = parser.add_subparsers(dest="operation", required=True)

    def add_bin_op(name: str, func: NumberFunc, arity: int) -> None:
        sp = subparsers.add_parser(name, help=f"{name} operation")
        sp.add_argument("args", nargs=arity, type=_parse_number)
        sp.set_defaults(func=func)

    add_bin_op("add", add, 2)
    add_bin_op("subtract", subtract, 2)
    add_bin_op("multiply", multiply, 2)
    add_bin_op("divide", divide, 2)
    add_bin_op("power", power, 2)

    # Average: variable number of inputs.
    sp = subparsers.add_parser("average", help="average of numbers")
    sp.add_argument("numbers", nargs="+", type=_parse_number)
    sp.set_defaults(func=average)

    sp = subparsers.add_parser("is_even", help="check if a number is even")
    sp.add_argument("n", type=_parse_number)
    sp.set_defaults(func=is_even)

    sp = subparsers.add_parser("factorial", help="factorial of a number")
    sp.add_argument("n", type=_parse_number)
    sp.set_defaults(func=factorial)

    sp = subparsers.add_parser("square_root", help="square root of a number")
    sp.add_argument("n", type=_parse_number)
    sp.set_defaults(func=square_root)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    ns = parser.parse_args(argv)

    func: NumberFunc = ns.func

    # Normalize arguments to match function signatures.
    if ns.operation in {"add", "subtract", "multiply", "divide", "power"}:
        result = func(*ns.args)
    elif ns.operation == "average":
        result = func(ns.numbers)
    elif ns.operation in {"is_even", "factorial", "square_root"}:
        result = func(ns.n)
    else:
        parser.error(f"unknown operation: {ns.operation}")
        return 2

    # CLI: single-shot output of the value.
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
