import math
import textwrap
import time

delay = 0.001

for f in [
    "exp",
    "sin",
    "cos",
    "tan",
    "asin",
    "acos",
    "atan",
    "atan2",
    "erf",
    "erfc",
    "factorial",
    "log",
    "log10",
    "sqrt",
    "sinh",
    "cosh",
    "tanh",
    "perm",
    "comb",
]:
    code = f"""\
    _{f} = math.{f}
    def {f}(*args):
        time.sleep(delay)
        return _{f}(*args)
    math.{f} = {f}
    """
    exec(textwrap.dedent(code))
