import subprocess
import sys


PYTHON = sys.executable


def run_calc(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [PYTHON, "-m", "calculator", *args],
        text=True,
        capture_output=True,
    )


def test_cli_help_lists_operations():
    proc = run_calc("--help")
    assert proc.returncode == 0
    out = proc.stdout + proc.stderr
    for op in [
        "add",
        "subtract",
        "multiply",
        "divide",
        "power",
        "average",
        "is_even",
        "factorial",
        "square_root",
    ]:
        assert op in out


def test_cli_add():
    proc = run_calc("add", "2", "3")
    assert proc.returncode == 0
    assert proc.stdout.strip() == "5"


def test_cli_divide():
    proc = run_calc("divide", "10", "4")
    assert proc.returncode == 0
    assert proc.stdout.strip() == "2.5"


def test_cli_average():
    proc = run_calc("average", "1", "2", "3", "4")
    assert proc.returncode == 0
    assert proc.stdout.strip() == "2.5"


def test_cli_rejects_non_numeric():
    proc = run_calc("add", "not-a-number", "3")
    assert proc.returncode != 0
    assert "invalid number" in (proc.stderr + proc.stdout).lower()
