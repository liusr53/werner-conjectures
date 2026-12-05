"""Rebuild every bracket coefficient by physical blocks and compare with the Bob-column algorithm."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod

from verify_werner_final_four import CASES, MONOMIAL_BASE, PAIR_CODE, coefficient_matrix, entry, main_component


@lru_cache(None)
def permutation_sign(indices):
    inversions = sum(x > y for k, x in enumerate(indices) for y in indices[k + 1:])
    return -1 if inversions % 2 else 1


def small_minor(matrix, left, right):
    """Cofactor expansion in the physical blocks (size at most five)."""
    if not left:
        return 1
    row, rest = left[0], left[1:]
    return sum((-1)**j * matrix[row][col] * small_minor(matrix, rest, right[:j] + right[j+1:])
               for j, col in enumerate(right))


def by_physical_blocks(matrix):
    singletons = {}
    nonsingletons = set()
    for i, row in enumerate(matrix):
        support = tuple(j for j, value in enumerate(row) if value)
        if len(support) == 1:
            singletons[i] = row[i]
        else:
            nonsingletons.add(support)
    options = []
    for block in sorted(nonsingletons):
        minors = []
        for size in range(len(block) + 1):
            subsets = list(combinations(block, size))
            for left, right in product(subsets, repeat=2):
                value = small_minor(matrix, left, right)
                if value:
                    minors.append((left, right, value))
        options.append(minors)

    @lru_cache(None)
    def column_terms(col, left, right):
        available = [p for p in range(5*col, 5*col + 5) if p in singletons]
        terms = []
        for shared in combinations(available, 2 - len(left)):
            a = tuple(sorted(p % 5 for p in left + shared))
            b = tuple(sorted(p % 5 for p in right + shared))
            weight = prod(singletons[p] for p in shared)
            # The same singleton rows occur on both sides. Cross-column signs
            # cancel, since left and right have equal counts in each column.
            flips = sum(x > s for x in left + right for s in shared)
            terms.append((PAIR_CODE[a] * MONOMIAL_BASE + PAIR_CODE[b], (-1)**flips * weight))
        return terms

    coefficients = Counter()
    for selection in product(*options):
        left = tuple(p for a, _, _ in selection for p in a)
        right = tuple(p for _, b, _ in selection for p in b)
        left_columns = tuple(tuple(p for p in left if p//5 == j) for j in range(7))
        right_columns = tuple(tuple(p for p in right if p//5 == j) for j in range(7))
        if any(len(a) != len(b) or len(a) > 2 for a, b in zip(left_columns, right_columns)):
            continue
        choices = [column_terms(j, a, b) for j, (a, b) in enumerate(zip(left_columns, right_columns))]
        if any(not c for c in choices):
            continue
        sign = permutation_sign(left) * permutation_sign(right)
        polynomial = {0: sign * prod(value for _, _, value in selection)}
        for terms in sorted(choices, key=len):
            expanded = Counter()
            for a, old in polynomial.items():
                for b, value in terms:
                    expanded[a + b] += old * value
            polynomial = expanded
        coefficients.update(polynomial)
    return {divmod(key, MONOMIAL_BASE): value for key, value in coefficients.items() if value}


if __name__ == "__main__":
    for case_id, words in CASES.items():
        basis = [(x, y) for y in main_component(words) for x in words]
        matrix = [[entry(a, b) for b in basis] for a in basis]
        reference = coefficient_matrix(matrix)
        rebuilt = by_physical_blocks(matrix)
        if reference != rebuilt:
            raise ArithmeticError(f"Coefficient tables differ for case {case_id}")
        print(f"{case_id}: all {len(rebuilt)} nonzero integer coefficients and their indices match.")
