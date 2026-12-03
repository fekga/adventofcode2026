from core import *


def main() -> None:
    data = load()
    nums = list(map(int, data.strip().split()))
    mc = Counter(nums).most_common()
    mul = lambda a, b: a * b
    print(reduce(mul, map(lambda t: t[0], mc[:3]), 1))
    print(reduce(mul, map(lambda t: t[0], mc[-3:]), 1))
