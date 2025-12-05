import math
import time

import pytest

import phys_601_math


def measure_runtime(f, *args):
    N = 10
    start = time.perf_counter_ns()
    for i in range(N):
        f(*args)
    stop = time.perf_counter_ns()
    return (stop - start) / N


def test_timing():
    t = measure_runtime(math.exp, 1)
    assert t == pytest.approx(0.001 * 1e9, rel=0.2)
