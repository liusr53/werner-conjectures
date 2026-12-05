"""Verify the five-word minimal-counterexample reduction (Python 3.8+, standard library).

Run with --list to print every remaining support as well as the summary table.
This file uses the exact, explicit Bob-basis block test from verify_werner.py.
"""

import argparse
from collections import Counter
from itertools import combinations, permutations, product
from math import prod
import sys

sys.dont_write_bytecode = True
from verify_werner import canonical_column, hamming, singleton_certificate, twice_local_entry


def triangle_mask(column):
    """Pack the six anchored triangles of five labelled words into six bits."""
    mask = 0
    for bit, (a, b) in enumerate(combinations(range(1, 5), 2)):
        if len({column[0], column[a], column[b]}) == 3:
            mask |= 1 << bit
    return mask


def null_subset(masks):
    """Find a nonempty subset with zero XOR, or return 0 for independence."""
    subsets = {0: 0}
    for i, mask in enumerate(masks):
        if mask in subsets:
            return subsets[mask] | (1 << i)
        subsets.update({value ^ mask: chosen | (1 << i)
                        for value, chosen in list(subsets.items())})
    return 0


def verify_prior_example():
    # The first three sites of A2 have zero combined triangle signature.
    alice = ("0000", "0001", "0110", "1010", "2222")
    masks = [triangle_mask(column) for column in zip(*alice)]
    assert masks == [32, 16, 48, 4]
    assert null_subset(masks) == 0b0111
    local_words = sorted({x[:3] for x in alice})
    reference = local_words[0]
    signs = {x: (-1) ** hamming(x, reference) for x in local_words}
    states = list(product(local_words, map("".join, product("012", repeat=3))))
    # Diagonal sign conjugation exactly turns the compression into its entrywise modulus.
    for (x, y), (z, w) in combinations(states, 2):
        entry = prod(twice_local_entry(*word) for word in zip(x, y, z, w))
        assert signs[x] * signs[z] * entry == abs(entry)
    signed_pair = (-1) ** hamming(alice[0], alice[1])
    assert 1 + 1 + 2 * signed_pair == 0  # (|x,x>+|z,z>)/sqrt(2) attains zero.
    print("A2: site masks 32,16,48,4; first three XOR to zero; exact minimum 0.")


def orbits(n, partitions, actions):
    seen = set()
    for selection in combinations(range(len(partitions)), n):
        if selection in seen:
            continue
        orbit = {tuple(sorted(action[i] for i in selection)) for action in actions}
        seen.update(orbit)
        words = tuple(zip(*(partitions[i] for i in selection)))
        if len(set(words)) == 5:
            yield selection, words


def run(list_remaining):
    partitions = sorted({canonical_column(col) for col in product(range(3), repeat=5)
                         if len(set(col)) == 3})
    assert len(partitions) == 25
    names = {column: i for i, column in enumerate(partitions)}
    actions = [[names[canonical_column(col[r] for r in perm)] for col in partitions]
               for perm in permutations(range(5))]
    masks = [triangle_mask(col) for col in partitions]
    expected = {4: (145, 125, 70, 55), 5: (533, 359, 306, 53), 6: (1657, 597, 597, 0)}
    print("copies  all_distinct_partitions  independent  certified_independent  remaining")
    for n in (4, 5, 6):
        counts = Counter()
        remaining = []
        for selection, words in orbits(n, partitions, actions):
            counts["all"] += 1
            dependent = bool(null_subset(masks[i] for i in selection))
            if dependent:
                if n == 4:
                    counts["dependent_certified_previously"] += int(singleton_certificate(words))
                continue
            counts["independent"] += 1
            if singleton_certificate(words):
                counts["certified"] += 1
            else:
                remaining.append(words)
        result = (counts["all"], counts["independent"], counts["certified"], len(remaining))
        assert result == expected[n], (n, result)
        print(n, *result, flush=True)
        if n == 4:
            assert counts["dependent_certified_previously"] == 11
            assert 145 - 125 - 11 == 9
        if list_remaining:
            for words in remaining:
                print(n, " ".join("".join(map(str, word)) for word in words))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="also print the 108 representatives")
    verify_prior_example()
    run(parser.parse_args().list)
