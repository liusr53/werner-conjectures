"""Exact checks for the four-word Werner-state calculation. Run with Python 3.8+."""

from fractions import Fraction
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod


def hamming(x, y):
    return sum(a != b for a, b in zip(x, y))


def twice_local_entry(a, b, c, d):
    """<ab|2W|cd> where W = I - |Omega><Omega|/2, with unnormalized Omega."""
    return 2 * int((a, b) == (c, d)) - int(a == b and c == d)


def scaled_entry(words, left_pair, right_pair):
    i, j = left_pair
    k, l = right_pair
    columns = zip(words[i], words[j], words[k], words[l])
    return prod(twice_local_entry(*column) for column in columns)


def expected_entry(words, left_pair, right_pair):
    """Predicted entry of 2**n H when each mixed word-pair decouples."""
    i, j = left_pair
    k, l = right_pair
    if i == j and k == l:
        return (-1) ** hamming(words[i], words[k])
    if left_pair == right_pair:
        return 2 ** hamming(words[i], words[j])
    return 0


def check_compression(words):
    pairs = list(product(range(len(words)), repeat=2))
    for left, right in combinations_with_replacement(pairs, 2):
        actual = scaled_entry(words, left, right)
        expected = expected_entry(words, left, right)
        if actual != expected:
            raise AssertionError((words, left, right, actual, expected))


def rayleigh(words, coefficients):
    """Rayleigh quotient for a sparse dictionary of real integer amplitudes."""
    norm2 = sum(value ** 2 for value in coefficients.values())
    numerator = sum(
        a * b * scaled_entry(words, left, right)
        for left, a in coefficients.items()
        for right, b in coefficients.items()
    )
    return Fraction(numerator, 2 ** len(words[0]) * norm2)


def check_examples():
    words = ("0000", "0111", "1012", "2220")
    check_compression(words)
    print("Four-word compression verified (16 x 16).")

    # Three odd pairwise distances make the all-positive diagonal triple negative.
    rank_three = {(i, i): 1 for i in range(3)}
    negative_value = rayleigh(words, rank_three)
    assert negative_value == Fraction(-1, 16)
    print(f"Rank-three diagonal triple gives Q = {negative_value}.")

    for i, j in combinations(range(4), 2):
        phase = -((-1) ** hamming(words[i], words[j]))
        assert rayleigh(words, {(i, i): 1, (j, j): phase}) == 0
    print("All 6 rank-two diagonal zero examples give Q = 0.")

    # 3I-J has eigenvalues 3,3,0, and is proportional to I-J/3.
    extremizer = {(i, j): 3 * int(i == j) - 1 for i, j in product(range(3), repeat=2)}
    total = sum(x * x for x in extremizer.values())
    off_diagonal = sum(x * x for (i, j), x in extremizer.items() if i != j)
    off_diagonal_mass = Fraction(off_diagonal, total)
    value = rayleigh(words, extremizer)
    assert (value, off_diagonal_mass) == (Fraction(1, 8), Fraction(1, 3))
    print(f"Rank-two extremizer gives Q = {value}, O = {off_diagonal_mass}, Q/O = {value / off_diagonal_mass}.")

    larger = ("0000", "1110", "0001", "1111", "2222")
    left, right = (0, 1), (2, 3)
    assert hamming(larger[0], larger[1]) == hamming(larger[2], larger[3]) == 3
    entries = tuple(Fraction(scaled_entry(larger, a, b), 16)
                    for a, b in [(left, left), (right, right), (left, right)])
    assert entries == (Fraction(1, 2), Fraction(1, 2), Fraction(-1, 2))
    assert rayleigh(larger, {left: 1, right: 1}) == 0
    print("Five-word example gives diagonal entries 1/2, coupling -1/2, and Q = 0.")


def check_column_patterns():
    # Relabel each column's symbols by order of first appearance.
    patterns = []
    for column in product(range(3), repeat=4):
        labels = tuple(dict.fromkeys(column))
        if labels == tuple(range(len(labels))):
            patterns.append(column)
    assert len(patterns) == 14

    # Permuting sites preserves all entries, so enumerate multisets of columns.
    total = 0
    tested = 0
    for columns in combinations_with_replacement(patterns, 4):
        total += 1
        words = tuple(zip(*columns))
        if len(set(words)) == 4 and any(len(set(column)) == 3 for column in columns):
            check_compression(words)
            tested += 1
    print(f"Checked all {tested} eligible four-site patterns among {total} column multisets.")


def check_one_sided_blocks():
    # Four rows and three symbols determine a unique duplicated pair per column.
    # The induction leaves only distinct duplicated pairs on three to six sites.
    column_types = []
    for first, second in combinations(range(4), 2):
        singles = iter((1, 2))
        column_types.append(tuple(0 if row in (first, second) else next(singles)
                                  for row in range(4)))
    tested = 0
    for length in range(3, 7):
        for columns in combinations(column_types, length):
            words = tuple(zip(*columns))
            assert len(set(words)) == 4
            blocks = defaultdict(list)
            for alice in words:
                for bob in product(range(3), repeat=length):
                    signature = tuple((site, a, b) for site, (a, b)
                                      in enumerate(zip(alice, bob)) if a != b)
                    blocks[signature].append((alice, bob))
            assert len(blocks.pop(())) == 4
            for signature, block in blocks.items():
                assert len(block) <= 2
                if any(bob in words for _, bob in block):
                    assert len(block) == 1
                for (x, y), (z, w) in combinations_with_replacement(block, 2):
                    entry = prod(twice_local_entry(*site) for site in zip(x, y, z, w))
                    assert entry == 2 ** len(signature) * (-1) ** hamming(x, z)
            tested += 1
    assert tested == 42
    print(f"Checked all {tested} distinct-pair patterns in the one-sided induction, including all Bob strings.")


def singleton_certificate(alice_words):
    """Check the exact block estimate in section 5 for one five-word support."""
    length = len(alice_words[0])
    blocks = defaultdict(list)
    for x in alice_words:
        for y in product(range(3), repeat=length):
            mismatch = tuple((i, a, b) for i, (a, b) in enumerate(zip(x, y)) if a != b)
            blocks[mismatch].append((x, y))
    available = Counter()
    required = Counter()
    for mismatch, block in blocks.items():
        weight = 2 ** len(mismatch)
        if len(block) == 1:
            available[block[0]] = weight
            continue
        rows = [x for x, _ in block]
        has_negative_triangle = any(
            (hamming(x, y) + hamming(y, z) + hamming(z, x)) % 2
            for x, y, z in combinations(rows, 3)
        )
        if has_negative_triangle:
            for x, _ in block:
                for z, bob in block:
                    if x != z:
                        required[x, bob] += 2 * weight
    return all(available[pair] >= cost for pair, cost in required.items())


def canonical_column(column):
    """Remove arbitrary symbol names, preserving the partition of the five rows."""
    names = {}
    return tuple(names.setdefault(symbol, len(names)) for symbol in column)


def check_five_word_classes():
    partitions = sorted({canonical_column(column) for column in product(range(3), repeat=5)
                         if len(set(column)) == 3})
    assert len(partitions) == 25
    indices = {column: i for i, column in enumerate(partitions)}
    relabelings = [[indices[canonical_column(column[row] for row in order)]
                    for column in partitions] for order in permutations(range(5))]
    seen = set()
    passed = 0
    valid = 0
    for selection in combinations(range(25), 4):
        if selection in seen:
            continue
        orbit = {tuple(sorted(action[i] for i in selection)) for action in relabelings}
        seen.update(orbit)
        alice = list(zip(*(partitions[i] for i in selection)))
        if len(set(alice)) == 5:
            valid += 1
            passed += int(singleton_certificate(alice))
    assert len(seen) == 12650
    assert (valid, passed) == (145, 81)
    print(f"Five-word supports after reductions: {valid} classes, {passed} certified, {valid-passed} inconclusive.")

    def as_words(strings):
        return [tuple(map(int, word)) for word in strings.split()]

    assert singleton_certificate(as_words("0000 0111 0222 1012 2101"))
    assert not singleton_certificate(as_words("0000 0001 0110 1010 2222"))


if __name__ == "__main__":
    check_examples()
    check_column_patterns()
    check_one_sided_blocks()
    check_five_word_classes()
