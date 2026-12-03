from core import *


def main() -> None:
    program = load().strip()
    order = "roygbv"
    dmap = {}
    for a, b in product(order, order):
        dmap[a, b] = (order * 2)[order.index(a) + 1 :].index(b) + 1

    total = 0
    step = "r"
    for c in program:
        total += dmap[step, c]
        step = c
    print(total)

    program = "".join(sorted(program, key="rvbgyo".index))
    total = 0
    step = "r"
    for c in program:
        total += dmap[step, c]
        step = c
    print(total)
