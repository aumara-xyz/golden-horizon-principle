#!/usr/bin/env python3
"""Reproduce all four finite checks from source. Run with Python 3.9+ and C++17."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from sys import executable
import json
import os

root = Path(__file__).resolve().parent
checks = root / "checks"

def verify(name, actual):
    expected = (checks / "results" / name).read_bytes()
    if name.endswith(".json"):
        match = json.loads(actual) == json.loads(expected)
    else:
        match = actual.splitlines() == expected.splitlines()
    if not match:
        raise ValueError(f"Results differ for {name}.\nObserved:\n{actual.decode()}")
    print(f"PASS  {name}  saved sha256 {sha256(expected).hexdigest()}", flush=True)

def main():
    with TemporaryDirectory(prefix="grid-checks-") as tmp:
        for test, result in [("certify", "physical"), ("placement_count", "schedules")]:
            verify(result + ".json", check_output(
                [executable, "-B", str(checks / (test + ".py"))], cwd=tmp))
        for test in ["wirings", "transitions"]:
            binary = str(Path(tmp) / test)
            run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                 str(checks / (test + ".cpp")), "-o", binary], cwd=tmp, check=True)
            verify(test + ".txt", check_output([binary], cwd=tmp))

if __name__ == "__main__":
    main()
