"""Exact verifier for the 104 endpoint certificates and the four residual intervals."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
import json
from math import prod
from pathlib import Path


HERE = Path(__file__).resolve().parent
HARD = {17, 21, 42, 53}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def word(s, n):
    return isinstance(s, str) and len(s) == n and set(s) <= set("012")


def local_product(left, right, unit=2, coupling=-1):
    """Numerator of the product of local entries unit*I + coupling*Omega Omega*."""
    x, y = left
    z, w = right
    return prod(unit * int(a == c and b == d) + coupling * int(a == b and c == d)
                for a, b, c, d in zip(x, y, z, w))


def physical_blocks(xs, bob_words=None):
    n = len(xs[0])
    blocks = defaultdict(list)
    bob = map("".join, product("012", repeat=n)) if bob_words is None else bob_words
    for y in bob:
        for x in xs:
            signature = tuple((i, a, b) for i, (a, b) in enumerate(zip(x, y)) if a != b)
            blocks[signature].append((x, y))
    return list(blocks.values())


def psd(matrix):
    """Exact symmetric Schur elimination, including zero diagonal pivots."""
    mat = matrix
    while mat:
        pivot = mat[0][0]
        if pivot < 0 or (pivot == 0 and any(mat[0])):
            return False
        if pivot == 0:
            mat = [row[1:] for row in mat[1:]]
        else:
            mat = [[pivot * mat[i][j] - mat[i][0] * mat[0][j]
                    for j in range(1, len(mat))] for i in range(1, len(mat))]
    return True


def inspect_term(t, xs):
    alice, bob, signs = t["alice"], t["bob"], t["alice_signs"]
    n, k = len(xs[0]), len(next(iter(alice.values())))
    require(1 <= k <= 3, "Virtual copy count")
    require(set(alice) <= set(xs) and set(signs) == set(alice), "Alice support or signs")
    require(all(v in (-1, 1) for v in signs.values()), "Non-unit sign")
    if "bob_signs" in t:
        require(set(t["bob_signs"]) == set(bob)
                and all(v in (-1, 1) for v in t["bob_signs"].values()), "Bob signs")
    require(all(word(y, n) for y in bob), "Invalid Bob key")
    require(all(word(y, k) for y in (*alice.values(), *bob.values())), "Invalid mapped ket")
    require(type(t["coefficient"]) is int and t["coefficient"] > 0, "Invalid multiplier")


def filtered_entry(t, left, right):
    x, y = left
    z, w = right
    alice, bob = t["alice"], t["bob"]
    if x not in alice or z not in alice or y not in bob or w not in bob:
        return 0
    virtual = local_product((alice[x], bob[y]), (alice[z], bob[w]))
    bob_signs = t.get("bob_signs", {})
    phase = t["alice_signs"][x] * t["alice_signs"][z] * bob_signs.get(y, 1) * bob_signs.get(w, 1)
    return t["coefficient"] * phase * virtual


def check_case(record, expected, bob_words=None):
    xs, terms = record["words"], record["terms"]
    require(xs == expected, "Unexpected support")
    for term in terms:
        inspect_term(term, xs)
    blocks = physical_blocks(xs, bob_words)
    for block in blocks:
        remainder = [[local_product(a, b) - sum(filtered_entry(t, a, b) for t in terms)
                      for b in block] for a in block]
        require(psd(remainder), ("non-PSD residual", record["id"], block))
    return len(terms), len(blocks), sum(len(block)**2 for block in blocks)


def connected_bob_parts(blocks):
    graph = defaultdict(set)
    for block in blocks:
        words = {y for _, y in block}
        for y in words:
            graph[y].update(words)
    while graph:
        component = set()
        stack = [next(iter(graph))]
        while stack:
            y = stack.pop()
            if y not in component:
                component.add(y)
                stack.extend(graph.pop(y) - component)
        yield component


def label_partitions(size):
    """All set partitions, with labels numbered by first occurrence."""
    if size == 0:
        yield ()
    else:
        for prefix in label_partitions(size - 1):
            for label in range(max(prefix, default=-1) + 2):
                yield prefix + (label,)


def check_classical_labels(xs, comp, inside):
    universe = list(xs) + sorted(comp - set(xs))
    indices = {w: i for i, w in enumerate(universe)}
    transitions = [(indices[x], indices[y], indices[z], indices[w])
                   for block in inside for (x, y), (z, w) in zip(block, block[1:])]
    triangles = list(combinations(range(1, len(xs)), 2))
    available = []
    for labels in label_partitions(len(universe)):
        if not all((labels[x] == labels[y] and labels[z] == labels[w])
                   or (labels[x] == labels[z] and labels[y] == labels[w])
                   for x, y, z, w in transitions):
            continue
        signature = sum(1 << bit for bit, (i, j) in enumerate(triangles)
                        if len({labels[0], labels[i], labels[j]}) == 3)
        available.append(signature)
    target = 0
    for column in zip(*xs):
        target ^= sum(1 << bit for bit, (i, j) in enumerate(triangles)
                      if len({column[0], column[i], column[j]}) == 3)
    require(len(available) == 13, "Compatibility count")
    require(not any(a ^ b ^ c == target
                    for a, b, c in combinations_with_replacement(set(available), 3)),
            "Found compatible three-coordinate relabeling")


def check_unresolved(xs):
    n = len(xs[0])
    blocks = physical_blocks(xs)
    active = []
    for comp in connected_bob_parts(blocks):
        if len(comp) <= 4:  # Covered by the all-copy, one-sided four-word result.
            continue
        inside = [b for b in blocks if b[0][1] in comp]
        if any(not psd([[local_product(a, c) for c in b] for a in b]) for b in inside):
            active.append((comp, inside))
    require(len(active) == 1 and len(active[0][0]) == 7, "Unexpected hard component")
    comp, inside = active[0]
    require(set(xs) <= comp and n == 4, "Hard support")
    check_classical_labels(xs, comp, inside)
    # Prove Q(endpoint) >= r*Q(interior) - epsilon*I block by block.
    # r=0.979, epsilon=0.00412. The same rational choices work in all four cases.
    r = Fraction(979, 1000)
    eps = Fraction(412, 100000)
    for block in inside:
        def entry(a, b):
            end = Fraction(local_product(a, b), 2**n)
            inner = Fraction(local_product(a, b, 10000, -4979), 10000**n)
            return end - r * inner + eps * int(a == b)
        require(psd([[entry(a, b) for b in block] for a in block]), "Interior bound failed")
    triangle = []
    for x, y, z in combinations(xs, 3):
        diag = [(p, p) for p in (x, y, z)]
        h = [[local_product(a, b) for b in diag] for a in diag]
        if h[0][1] * h[1][2] * h[0][2] < 0:
            v = (1, -h[0][1], -h[0][2])
            require(sum(v[i]*v[j]*h[i][j] for i in range(3) for j in range(3)) == -3,
                    "Rank-three example")
            require(h[0][0] + h[1][1] + 2*v[1]*h[0][1] == 0, "Rank-two zero")
            triangle = [x, y, z]
            break
    require(bool(triangle), "Missing triangle")
    return sorted(comp)


def main():
    old = (HERE / "五词剩余支撑.txt").read_text(encoding="utf-8-sig").splitlines()
    rows = [v[1:] for v in map(str.split, old)
            if len(v) == 6 and v[0] in ("4", "5") and all(word(x, int(v[0])) for x in v[1:])]
    require(len(rows) == 108 and len({tuple(r) for r in rows}) == 108, "Input list")
    bundle = json.loads((HERE / "werner_104_certificates.json").read_text(encoding="utf-8"))
    records = bundle["cases"]
    ids = [r["id"] for r in records]
    require(len(ids) == 104 and set(ids) == set(range(108)) - HARD, "Certificate IDs")
    counts = Counter()
    terms = blocks = entries = 0
    for rec in records:
        additions = check_case(rec, rows[rec["id"]])
        terms += additions[0]
        blocks += additions[1]
        entries += additions[2]
        counts[len(rec["words"][0])] += 1
    print(f"Certified {counts[4]} four-copy and {counts[5]} five-copy supports.")
    print(f"Checked {terms} local-filter terms, {blocks} residual blocks, {entries} within-block entries.")
    restrictions = bundle["six_column_restrictions"]
    require(len(restrictions) == 28, "Expected 28 six-column restrictions")
    for i in sorted(HARD):
        bob = check_unresolved(rows[i])
        records_i = [record for record in restrictions if record["id"] == i]
        actual = {frozenset(record["bob_words"]) for record in records_i}
        require(actual == {frozenset(bob) - {y} for y in bob} and len(records_i) == 7,
                "Missing six-column subset")
        for record in records_i:
            check_case(record, rows[i], record["bob_words"])
        print(f"ID {i}: 5 x {len(bob)}, exact interval [-0.00412, 0] using interior theorem.")
    print("All 28 six-column deletions pass the exact block test.")


if __name__ == "__main__":
    main()
