"""Verify the four exceptional 5 x 7 Werner compressions using integer arithmetic.

Run: python verify_werner_final_four.py

For a 5 x 2 matrix U, the determinant of H restricted by I_7 (tensor) U
is a Hermitian form in degree-seven monomials in the ten minors of U.
The Cauchy--Binet expansion chooses two of five Alice rows per Bob column,
on the left and on the right. This script reconstructs the form and proves
strict row diagonal dominance. H has one negative eigenvalue, hence the
compression has at most one. Its determinant is positive on a dense open set,
so its compression is positive there and positive semidefinite everywhere.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path


CASES = {
    17: ("0000", "0011", "0102", "1020", "2200"),
    21: ("0000", "0011", "0102", "1020", "2211"),
    42: ("0000", "0011", "0102", "1122", "2211"),
    53: ("0000", "0011", "1102", "1211", "2122"),
}
EXPECTED = {
    17: (63620, 11324, 103079215104),
    21: (62976, 11324, 103079215104),
    42: (60278, 11324, 103079215104),
    53: (38742, 11368, 206158430208),
}
PAIRS = list(combinations(range(5), 2))
PAIR_CODE = {pair: 8 ** j for j, pair in enumerate(PAIRS)}
MONOMIAL_BASE = 8 ** len(PAIRS)


def entry(first, second):
    """Matrix element of (2I-|Omega><Omega|) to the fourth tensor power."""
    x, y = first
    z, v = second
    return prod(2 * int((a, b) == (c, d)) - int(a == b and c == d)
                for a, b, c, d in zip(x, y, z, v))


def main_component(words):
    """Find the connected Bob component containing the physically matched words."""
    mismatch_groups = defaultdict(list)
    for x in words:
        for letters in product("012", repeat=4):
            y = "".join(letters)
            key = tuple((k, a, b) for k, (a, b) in enumerate(zip(x, y)) if a != b)
            mismatch_groups[key].append(y)
    neighbors = defaultdict(set)
    for group in mismatch_groups.values():
        for y in group:
            neighbors[y].update(group)
    seen = {words[0]}
    todo = [words[0]]
    while todo:
        others = neighbors[todo.pop()] - seen
        todo.extend(others)
        seen.update(others)
    assert set(words) <= seen and len(seen) == 7
    return sorted(seen)


def bareiss(matrix):
    """Determinant by exact fraction-free elimination with row interchange."""
    if not matrix:
        return 1
    a = [row.copy() for row in matrix]
    n = len(a)
    sign = previous = 1
    for k in range(n - 1):
        if not a[k][k]:
            pivot_row = next((j for j in range(k + 1, n) if a[j][k]), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) // previous
        previous = pivot
    return sign * a[-1][-1]


def negative_index(matrix):
    """Number of negative eigenvalues by symmetric rational congruences."""
    a = [[Fraction(v) for v in row] for row in matrix]
    count = 0
    while a:
        i = next((j for j in range(len(a)) if a[j][j]), None)
        if i is not None:
            rest = [j for j in range(len(a)) if j != i]
            pivot = a[i][i]
            count += int(pivot < 0)
            a = [[a[j][k] - a[j][i] * a[i][k] / pivot for k in rest] for j in rest]
            continue
        edge = next(((j, k) for j, k in combinations(range(len(a)), 2) if a[j][k]), None)
        if edge is None:
            break
        j, k = edge
        rest = [i for i in range(len(a)) if i not in edge]
        # [[0,t],[t,0]] contributes one negative direction.
        count += 1
        pivot = a[j][k]
        a = [[a[r][s] - (a[r][j] * a[k][s] + a[r][k] * a[j][s]) / pivot
              for s in rest] for r in rest]
    return count


def column_options(column, h, singletons, block_digits):
    """Group column pair choices by their non-singleton rows, summing singleton factors later."""
    pairs = list(combinations(range(5 * column, 5 * (column + 1)), 2))
    groups = defaultdict(list)
    for lp, rp in product(pairs, repeat=2):
        shared = tuple(p for p in lp if p in singletons)
        if shared != tuple(p for p in rp if p in singletons):
            continue
        left = tuple(p for p in lp if p not in singletons)
        right = tuple(p for p in rp if p not in singletons)
        # Move both copies of every shared singleton to the front. Signs from
        # other Bob columns cancel because left and right sizes there agree.
        signs = (-1) ** sum(p > s for s in shared for p in left + right)
        factor = signs * prod(h[s][s] for s in shared)
        left_pair = tuple(p % 5 for p in lp)
        right_pair = tuple(p % 5 for p in rp)
        code = PAIR_CODE[left_pair] * MONOMIAL_BASE + PAIR_CODE[right_pair]
        groups[left, right].append((code, factor))
    options = []
    for (left, right), terms in groups.items():
        imbalance = sum(block_digits[p] for p in left) - sum(block_digits[p] for p in right)
        options.append((left, right, imbalance, terms))
    return options


def coefficient_matrix(h):
    # Every nontrivial physical block is dense, and a row's nonzero support
    # identifies the block. A nonzero minor must choose equal counts per block.
    multi = {}
    singletons = set()
    for i, row in enumerate(h):
        support = tuple(j for j, v in enumerate(row) if v)
        if len(support) == 1:
            singletons.add(i)
        else:
            multi.setdefault(support, len(multi))
    block_digits = {p: 16 ** i for support, i in multi.items() for p in support}
    options = [column_options(j, h, singletons, block_digits) for j in range(7)]
    coefficients = Counter()
    for selection in product(*options):
        if sum(choice[2] for choice in selection):
            continue
        left = [p for choice in selection for p in choice[0]]
        right = [p for choice in selection for p in choice[1]]
        minor = bareiss([[h[i][j] for j in right] for i in left])
        if not minor:
            continue
        polynomial = {0: minor}
        for terms in sorted((choice[3] for choice in selection), key=len):
            updated = defaultdict(int)
            for code, value in polynomial.items():
                for exponent, multiplier in terms:
                    updated[code + exponent] += value * multiplier
            polynomial = updated
        coefficients.update(polynomial)
    return {divmod(k, MONOMIAL_BASE): v for k, v in coefficients.items() if v}


def generic_determinant(h, gram):
    # All ten minors of the 5 x 2 matrix U with rows (1,i) are nonzero.
    rows = [(1, i) for i in range(5)]
    compressed = [[0] * 14 for _ in range(14)]
    for i, row in enumerate(h):
        bi, ai = divmod(i, 5)
        for j, value in enumerate(row):
            if value:
                bj, aj = divmod(j, 5)
                for p, q in product(range(2), repeat=2):
                    compressed[2 * bi + p][2 * bj + q] += rows[ai][p] * rows[aj][q] * value
    direct = bareiss(compressed)
    minors = [j - i for i, j in PAIRS]
    monomials = {a for a, b in gram} | {b for a, b in gram}
    values = {a: prod(v ** ((a // 8 ** k) % 8) for k, v in enumerate(minors)) for a in monomials}
    assert sum(c * values[a] * values[b] for (a, b), c in gram.items()) == direct
    assert direct > 0
    return direct


def verify(case_id, words):
    ys = main_component(words)
    basis = [(x, y) for y in ys for x in words]
    h = [[entry(p, q) for q in basis] for p in basis]
    assert negative_index(h) == 1
    gram = coefficient_matrix(h)
    assert all(gram.get((b, a)) == c for (a, b), c in gram.items())
    margins = Counter()
    for (a, b), value in gram.items():
        margins[a] += value if a == b else -abs(value)
    stats = (len(gram), len(margins), min(margins.values()))
    assert stats == EXPECTED[case_id] and stats[-1] > 0
    direct = generic_determinant(h, gram)
    print(f"{case_id}: coefficients={stats[0]}, monomials={stats[1]}, min_margin={stats[2]}, "
          f"negative_index=1, sample_det={direct}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run the verifier with normal Python settings so all assertions are enabled.")
    catalog = Path(__file__).with_name("五词剩余支撑.txt")
    if catalog.is_file():
        lines = [p[1:] for line in catalog.read_text(encoding="utf-8-sig").splitlines()
                 if len(p := line.split()) == 6 and p[0] in ("4", "5")]
        assert all(tuple(lines[k]) == words for k, words in CASES.items())
    for case_id, words in CASES.items():
        verify(case_id, words)
