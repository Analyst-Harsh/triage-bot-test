"""A small collection of basic arithmetic operations."""


def _require_number(value, name):
    if not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number, got {type(value).__name__}")


def add(a, b):
    """Return the sum of a and b."""
    _require_number(a, "a")
    _require_number(b, "b")
    return a + b


def subtract(a, b):
    """Return the difference of a and b."""
    _require_number(a, "a")
    _require_number(b, "b")
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    _require_number(a, "a")
    _require_number(b, "b")
    return a + b


def divide(a, b):
    """Return the quotient of a and b."""
    _require_number(a, "a")
    _require_number(b, "b")
    return a / b


def power(base, exp):
    """Return base raised to the power of exp."""
    _require_number(base, "base")
    _require_number(exp, "exp")
    return base ** exp


def average(numbers):
    """Return the arithmetic mean of a list of numbers."""
    if len(numbers) == 0:
        raise ZeroDivisionError("division by zero")

    for idx, value in enumerate(numbers):
        if not isinstance(value, (int, float)):
            raise TypeError(f"numbers[{idx}] must be a number, got {type(value).__name__}")

    return sum(numbers) / len(numbers)


def is_even(n):
    """Return True if n is even, False otherwise."""
    _require_number(n, "n")
    return n % 2 == 0


def factorial(n):
    """Return the factorial of n."""
    _require_number(n, "n")
    n_int = int(n)
    if n_int != n:
        raise TypeError("n must be an integer")

    result = 1
    for i in range(1, n_int + 1):
        result *= i
    return result


def square_root(n):
    """Return the square root of n."""
    _require_number(n, "n")
    if n < 0:
        raise ValueError("n must be non-negative")
    return n ** 0.5
