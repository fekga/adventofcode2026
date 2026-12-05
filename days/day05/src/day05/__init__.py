from core import *


class RegexEqual(str):
    def __eq__(self, pattern):
        return bool(re.search(pattern, self))


@cache
def bksp(number):
    s = str(number)[:-1]
    if not s:
        return 0
    return int(s)


@cache
def mul(number, m):
    return m * number


@cache
def octo(number):
    return int(oct(number)[2:])


@cache
def div(number, d):
    return number // d


@cache
def app(number, v):
    return number * 10 + v


@cache
def subt(number, a, b):
    s = str(number)
    return int(s.replace(str(a), str(b)))


def operator(button):
    match button:
        case cbksp if form := re.match(r"\[bksp\]", button):
            return bksp
        case cmul if form := re.match(r"\[\*(\d)\]", button):
            return partial(mul, m=int(form.group(1)))
        case cocto if form := re.match(r"\[oct\]", button):
            return octo
        case cdiv if form := re.match(r"\[/(\d)\]", button):
            return partial(div, d=int(form.group(1)))
        case cnum if form := re.match(r"\[(\d)\]", button):
            return partial(app, v=int(form.group(1)))
        case csubt if form := re.match(r"\[(\d)->(\d)\]", button):
            return partial(subt, a=int(form.group(1)), b=int(form.group(2)))


def limit(f):
    def wrapper(number):
        fn = f(number)
        if fn >= 10_000:
            return number
        return fn

    return wrapper


def main() -> None:
    data = load().strip()
    # data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    buttons = data.split()
    buttonfuncs = {}
    for button in buttons:
        f = operator(button)
        buttonfuncs[button] = f

    values = {0}
    for bfs in product(buttonfuncs.items(), repeat=3):
        value = 0
        tempvals = set()
        for name, bf in bfs:
            value = bf(value)
            tempvals.add(value)
        values |= tempvals
    print(sum(values))

    results = set()
    while values:
        v = values.pop()
        if v in results:
            continue
        results.add(v)
        for bf in buttonfuncs.values():
            b = bf(v)
            if b >= 10_000:
                continue
            values.add(b)
    print(sum(results))
