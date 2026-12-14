"""64-Maze Blitz: exact shortest path (S to E) for up to 64 grid mazes.

Reads a batch from /input/<id>.in and writes one line per maze to
/output/<id>.out; with no /input directory it reads stdin and writes
stdout (the public sample style). Input: line 1 is T (1..64); each maze
is 'R C' then R rows of C chars ('.' open, '#' wall, 'S' start, 'E'
exit). Output: minimum 4-directional steps, or -1 if unreachable.

Speed: one bytes.split() parses everything; each grid is flattened into
a bytearray with a one-cell wall border so neighbour checks need no
bounds tests; bidirectional BFS expands the smaller frontier first and
a single signed distance list serves both sides, so meeting the other
frontier is one list lookup per neighbour.
"""
import os
import sys


def solve_batch(data):
    toks = data.split()
    if not toks:
        return ""
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(toks[pos])
        c = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + r]
        pos += r
        out.append(str(solve_one(rows, r, c)))
    return "\n".join(out) + "\n"


def solve_one(rows, r, c):
    w = c + 2
    grid = bytearray(b"#" * w)
    start = goal = -1
    for i, row in enumerate(rows):
        grid += b"#"
        base = len(grid)
        grid += row
        grid += b"#"
        s = row.find(b"S")
        if s >= 0:
            start = base + s
        e = row.find(b"E")
        if e >= 0:
            goal = base + e
    grid += b"#" * w
    if start < 0 or goal < 0:
        return -1
    if start == goal:
        return 0
    # dist > 0: reached from S at dist-1 steps; dist < 0: from E.
    dist = [0] * len(grid)
    dist[start] = 1
    dist[goal] = -1
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    steps = (-w, w, -1, 1)
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            mark = depth_a + 1
            for cell in front_a:
                for st in steps:
                    nb = cell + st
                    d = dist[nb]
                    if d == 0:
                        if grid[nb] != 35:  # '#'
                            dist[nb] = mark
                            nxt.append(nb)
                    elif d < 0:
                        return depth_a - d - 1
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            mark = -depth_b - 1
            for cell in front_b:
                for st in steps:
                    nb = cell + st
                    d = dist[nb]
                    if d == 0:
                        if grid[nb] != 35:
                            dist[nb] = mark
                            nxt.append(nb)
                    elif d > 0:
                        return depth_b + d - 1
            front_b = nxt
    return -1


def main():
    if os.path.isdir("/input"):
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
        if names:
            os.makedirs("/output", exist_ok=True)
            for name in names:
                with open(os.path.join("/input", name), "rb") as fh:
                    result = solve_batch(fh.read())
                out_name = name[:-3] + ".out"
                with open(os.path.join("/output", out_name), "w") as fh:
                    fh.write(result)
            return
    sys.stdout.write(solve_batch(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
