"""Search four-copy qutrit Werner expectations on two 5-by-81 supports, using NumPy."""

from fractions import Fraction
from itertools import combinations, product
import os

# Small SVDs dominate this search.
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np


ALICE_SUPPORTS = (
    ("0000", "0111", "0222", "1012", "2101"),
    ("0000", "0001", "0110", "1010", "2222"),
)
BOB = tuple("".join(word) for word in product("012", repeat=4))
SEED = 20261126
MAX_STEPS = 100000
STOP = 1e-14
NEGATIVE_THRESHOLD = -1e-10


def scaled_operator(alice):
    """Build 16 W^tensor4 exactly in the computational basis of the support."""
    states = list(product(alice, BOB))
    matrix = np.ones((len(states), len(states)), dtype=np.int16)
    for site in range(4):
        a = np.array([x[site] for x, _ in states])
        b = np.array([y[site] for _, y in states])
        identical = (a[:, None] == a) & (b[:, None] == b)
        paired = a == b
        matrix *= 2 * identical - (paired[:, None] & paired)
    return matrix


def reference(coefficients, matrix):
    vector = coefficients.ravel()
    return Fraction(int(vector @ matrix @ vector), 16 * int(vector @ vector))


def project_rank_two(matrix):
    u, s, vh = np.linalg.svd(matrix, full_matrices=False)
    return (u[:, :2] * (s[:2] / np.linalg.norm(s[:2]))) @ vh[:2]


def descend(initial, apply):
    current = project_rank_two(initial)
    applied = apply(current)
    energy = np.vdot(current, applied).real
    for iteration in range(1, MAX_STEPS + 1):
        # W has operator norm 1. Use a fixed step below its reciprocal.
        candidate = project_rank_two(current - 0.95 * applied)
        applied = apply(candidate)
        new_energy = np.vdot(candidate, applied).real
        if new_energy > energy + 1e-12:
            raise ArithmeticError("Unexpected energy increase")
        if abs(energy - new_energy) < STOP:
            return new_energy, iteration
        energy, current = new_energy, candidate
    return energy, MAX_STEPS


def negative_control(alice, matrix, bob_words):
    """Find a triple with equal diagonal entries and three negative gauged couplings."""
    width = len(BOB)
    shape = (len(alice), width)
    for first, second, third in combinations(range(len(bob_words)), 3):
        rows = (first, second, third)
        columns = [BOB.index(bob_words[i]) for i in rows]
        if len(set(columns)) != 3:
            continue
        positions = [i * width + j for i, j in zip(rows, columns)]
        a, b, c = positions
        scale = int(matrix[a, a])
        diagonal = matrix[positions, positions]
        coupling = matrix[[a, a, b], [b, c, c]]
        if not (np.all(diagonal == scale) and np.all(abs(coupling) == scale)):
            continue
        first_sign, second_sign, last_sign = np.sign(coupling)
        if first_sign * second_sign * last_sign < 0:
            triple = np.zeros(shape, dtype=np.int64)
            triple[rows, columns] = [1, -first_sign, -second_sign]
            pair = triple.copy()
            pair[third, :] = 0
            assert reference(pair, matrix) == 0
            assert reference(triple, matrix) == Fraction(-scale, 16)
            return triple, pair
    raise ValueError("No negative control found among the candidate word pairs")


def search_support(alice, control_bob, rng):
    matrix = scaled_operator(alice)
    assert np.array_equal(matrix, matrix.T)
    triple, pair = negative_control(alice, matrix, control_bob)
    shape = triple.shape
    print("Alice words:", ", ".join(alice))
    print(f"Exact controls: rank two Q = {reference(pair, matrix)}; "
          f"rank three Q = {reference(triple, matrix)}.")

    rows, cols = np.nonzero(matrix)
    weights = matrix[rows, cols] / 16

    def apply(coefficients):
        out = np.zeros(matrix.shape[0], dtype=np.complex128)
        np.add.at(out, rows, weights * coefficients.ravel()[cols])
        return out.reshape(shape)

    for label, starts in (("random complex", 24), ("perturbed triple", 8)):
        values, steps = [], []
        for _ in range(starts):
            sample = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
            if label == "perturbed triple":
                sample = triple + 0.015 * sample
            result, count = descend(sample, apply)
            values.append(result)
            steps.append(count)
        violations = sum(value < NEGATIVE_THRESHOLD for value in values)
        capped = sum(count == MAX_STEPS for count in steps)
        print(f"{label}: {starts} starts, min {min(values):.12g}, max {max(values):.12g}, "
              f"below {NEGATIVE_THRESHOLD:g}: {violations}, cap reached: {capped}.")


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    print(f"Seed {SEED}; step cap {MAX_STEPS}; energy-change tolerance {STOP:g}.")
    search_support(ALICE_SUPPORTS[0], ("1000", "1111", "1222"), rng)
    search_support(ALICE_SUPPORTS[1], ALICE_SUPPORTS[1], rng)
