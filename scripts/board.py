"""Build a self-contained rehearsal board from timed floor positions."""
import argparse
import json
import math
from pathlib import Path


def expect(ok, message):
    if not ok:
        raise ValueError(message)


def number(n):
    return type(n) in (float, int) and math.isfinite(n)


def label(s):
    return isinstance(s, str) and s.strip()


def validate(d):
    def vector(v, length):
        return isinstance(v, list) and len(v) == length and all(map(number, v))

    def point(p):
        return vector(p, 2) and all(0 <= v <= limit for v, limit in zip(p, d["room"]))

    def timeline(name, minimum):
        rows = d[name]
        expect(isinstance(rows, list) and len(rows) >= minimum, f"need {minimum} or more {name}")
        previous = None
        for i, row in enumerate(rows):
            expect(isinstance(row, list) and row and number(row[0]), f"bad time at {name}[{i}]")
            t = row[0]
            expect(t == 0 if previous is None else t > previous,
                   f"{name} must start at zero and increase at index {i}")
            previous = t
            yield i, row

    expect(isinstance(d, dict) and label(d["title"]), "supply a title")
    expect(vector(d["room"], 2) and min(d["room"]) > 0, "room needs positive width and depth")
    expect(number(d["fov"]) and 0 < d["fov"] < 180, "horizontal fov must be between 0 and 180")
    expect(number(d["height"]) and d["height"] > 0, "height must be positive")
    names = d["actors"]
    expect(isinstance(names, list) and names and all(map(label, names))
           and len(set(names)) == len(names), "give each actor a unique name")
    expect(isinstance(d["marks"], dict) and all(label(k) and point(v) for k, v in d["marks"].items()),
           "marks must be named points inside the room")
    for i, row in timeline("keys", 2):
        expect(len(row) == len(names) + 2, f"key {i} needs one point per actor")
        expect(vector(row[1], 3) and point(row[1][:2]), f"bad camera [x,y,yaw] at key {i}")
        for actor, pos in zip(names, row[2:]):
            expect(point(pos), f"bad position for {actor} at key {i}")
    for i, row in timeline("beats", 1):
        expect(len(row) == 4 and all(map(label, row[1:])), f"bad cue at beat {i}")
        expect(row[0] < d["keys"][-1][0], f"beat {i} starts after the last playable moment")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.plan.read_text(encoding="utf-8"))
        validate(data)
        template = Path(__file__).with_name("board.html").read_text(encoding="utf-8")
        payload = json.dumps(data, ensure_ascii=True).replace("<", r"\u003c")
        with args.output.open("x", encoding="utf-8") as out:
            out.write(template.replace("__PLAN__", payload))
    except (ValueError, KeyError, OSError, OverflowError) as err:
        parser.error(str(err))
    print(f'{args.output} · {data["keys"][-1][0]} s · {len(data["beats"])} beats')


if __name__ == "__main__":
    main()
