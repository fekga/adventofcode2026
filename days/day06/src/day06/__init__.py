from core import *


def main() -> None:
    data = load().strip()
    lines = data.split("\n")
    conns = defaultdict(set)
    every = set()
    for line in lines:
        i, other = line.split("-")
        i = int(i)
        other = list(map(int, other.split(",")))
        every.add(i)
        every |= set(other)
        conns[i] |= set(other)
        for o in other:
            conns[o].add(i)

    grid = {}
    # hardcoded initial values
    # chosen one corner with two connections
    # saving light ID -> coordinate and inverse in the same dict, key decides the value
    grid[0, 0] = 315
    grid[0, 1] = 59
    grid[1, 0] = 1150

    grid[315] = 0, 0
    grid[59] = 0, 1
    grid[1150] = 1, 0

    seen = {315}
    visit = deque([59, 1150])
    while visit:
        v = visit.popleft()
        if v in seen:
            continue
        if not (rem := conns[v] - seen - grid.keys()):
            seen.add(v)
            continue

        pv = grid[v]
        if len(rem) == 1:
            # can be only to the right
            pr = pv[0] + 1, pv[1]
            r = rem.pop()
            grid[r] = pr
            grid[pr] = r
            visit.append(r)
            seen.add(v)
            continue

        # get common connection with bottom&right
        pw = pv[0] + 1, pv[1] - 1
        w = grid[pw]
        common = conns[v] & conns[w] - seen
        # should be between the two but above them, so get the max
        pc = max(pv[0], pw[0]), max(pv[1], pw[1])

        t = ((conns[v] - common) - seen).pop()

        c = common.pop()
        grid[c] = pc
        grid[pc] = c
        visit.append(c)

        # remaining can be only upwards
        pt = pv[0], pv[1] + 1
        grid[t] = pt
        grid[pt] = t
        visit.appendleft(t)
        seen.add(v)

    # center
    print(grid[20, 20])

    # display grid Y going upwards
    # for y in range(40, -1, -1):
    #     for x in range(41):
    #         print(f"{grid[x, y]: >4} ", end="")
    #     print()

    # paper math, should be different for other input
    print(f"{60 - grid[2026][0]},{grid[2026][1] + 26}")
