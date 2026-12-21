"""Check the finite inputs for the weighted tiling and separation lemmas.

Run python3 verify.py in any directory with the two data files beside this
script. Python 3.9 or newer suffices. All checks use exact integer arithmetic.

astra-pattern-tiles.txt has square headers (width, count, order, page).
Order and page refer to Stuart Anderson's simple perfect squared squares
catalogues at https://www.squaring.net/sq/ss/spss/o27/spsso27.pdf and the
corresponding o28 and o29 volumes. Zeros denote constructed boards, none
of which are selected for the palettes. picture-unit-tiles.txt has rectangle
headers (width, height, count). These rectangles were obtained from
unit-conductance triangulated grids. After either header come count rows
(left, bottom, side). Only the coordinates are needed to prove the tilings.
"""

from itertools import combinations
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def boards(name, square):
    """Check containment, disjoint interiors, area and perfectness."""
    lines = iter(Path(__file__).with_name(name).read_text(encoding="ascii").splitlines())
    for number, header in enumerate(lines, 1):
        where = f"{name}, board {number}"
        if square:
            w, count, order, page = map(int, header.split())
            h = w
            require((order == page == 0) or
                    (order == count and order in (27, 28, 29) and page > 0),
                    f"{where}: invalid source fields")
        else:
            w, h, count = map(int, header.split())
        require(min(w, h) > 0 and count >= 2, f"{where}: invalid dimensions or count")
        cells = []
        for _ in range(count):
            x, y, side = map(int, next(lines, "").split())
            require(0 <= x < x + side <= w and 0 <= y < y + side <= h,
                    f"{where}: invalid tile {(x, y, side)}")
            cells.append((x, y, side))
        sides = [s for x, y, s in cells]
        require(len(set(sides)) == count, f"{where}: repeated size")
        require(sum(s*s for s in sides) == w*h, f"{where}: wrong area")
        for (x, y, s), (u, v, t) in combinations(cells, 2):
            require(x+s <= u or u+t <= x or y+s <= v or v+t <= y,
                    f"{where}: overlapping interiors")
        yield w, sides


def check_palettes(fib):
    squares = list(boards("astra-pattern-tiles.txt", square=True))
    require(len(squares) == 283, "wrong square count")
    templates = [(w, sides) for w, sides in squares
                 if 200 < w < 2010 and all(w % p for p in range(2, isqrt(w)+1))]
    require(len(templates) == len({w for w, sides in templates}) == 227,
            "expected 227 distinct prime widths")
    require(fib[60] > 2010**2, "insufficient separation beyond round 39")

    for k, expected in enumerate((36077, 36085, 36121)):
        palette = templates[k::3]
        # Multiply c F_(3j+1) by the same common denominator in every round.
        denominator = prod(w for w, sides in palette)
        normalized = [[s * (denominator // w) for s in sides] for w, sides in palette]
        flat = [v for row in normalized for v in row]
        require(len(set(flat)) == len(flat), f"palette {k}: repeated normalized label")
        used = set()
        for j in range(40):
            chosen = 0
            for row in normalized:
                labels = {v * fib[3*j+1] for v in row}
                if used.isdisjoint(labels):
                    used.update(labels)
                    chosen += 1
                    if chosen == 33:
                        break
            require(chosen == 33, f"palette {k}, round {j}: only {chosen} boards")
        require(len(used) == expected, f"palette {k}: unexpected label count")
        print(f"Palette {k}: {len(palette)} boards, 40 rounds, {len(used)} distinct labels")


def check_anchors(fib):
    rectangles = list(boards("picture-unit-tiles.txt", square=False))
    require(len(rectangles) == 3, "expected three anchors")
    widths = [w for w, sides in rectangles]
    require(all(gcd(a, b) == 1 for a, b in combinations(widths, 2)),
            "anchor widths are not pairwise coprime")
    marks = []
    for w, sides in rectangles:
        require(len(sides) == 97 and max(sides) < w, "invalid anchor inventory")
        marks.extend([w] + sides)

    # Remove every prime supported on a possible template factor or F_1,...,F_400.
    # Unequal residues after stripping rule out s c F_i = t d F_j when i=j
    # or both indices are at most 400. Otherwise the reduced numerator of the
    # larger Fibonacci number divided by the smaller is at least F_200.
    support = lcm(factorial(2010), *fib[1:401])
    residuals = set()
    for mark in marks:
        x = mark
        while True:
            divisor = gcd(x, support)
            if divisor == 1:
                break
            x //= divisor
        require(x not in residuals, f"repeated stripped mark at {mark}")
        residuals.add(x)
    require(fib[200] > max(marks) * 2010**2, "insufficient large-index separation")
    print(f"Anchors: {len(rectangles)} coprime widths, {len(residuals)} distinct stripped marks")


if __name__ == "__main__":
    fibonacci = [0, 1]
    while len(fibonacci) <= 400:
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
    check_palettes(fibonacci)
    check_anchors(fibonacci)
    print("All finite checks passed.")
