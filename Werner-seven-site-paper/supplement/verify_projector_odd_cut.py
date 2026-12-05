"""Exact certificate for 105 p7 <= 3 p1 + 9 p3 + 5 p5.

Columns are the nonnegative squared Pauli-Weyl correlations, the identically
zero correlations specified by correction, and two individual probabilities.
Solve a square integer coefficient identity using rational arithmetic only.
"""
from fractions import Fraction as F
from itertools import product
from math import comb


def physical(j, k):
    return sum(comb(j,s)*(-4)**s*comb(6-j,k-s)*2**(k-s)
               for s in range(max(0,k+j-6), min(k,j)+1))


def unique_solution(matrix, target):
    size = len(target)
    rows = [[F(value) for value in row] + [F(t)] for row,t in zip(matrix,target)]
    for c in range(size):
        pivot = next(i for i in range(c,size) if rows[i][c])
        rows[pivot], rows[c] = rows[c], rows[pivot]
        scale = rows[c][c]
        rows[c] = [value/scale for value in rows[c]]
        for i in range(size):
            if i != c:
                factor = rows[i][c]
                rows[i] = [x-factor*y for x,y in zip(rows[i],rows[c])]
    solution = [row[-1] for row in rows]
    assert all(sum(a*b for a,b in zip(row,solution))==t for row,t in zip(matrix,target))
    return solution


def verify():
    sectors = [(a,b,j) for a,b,j in product(range(2),range(2),range(7)) if (a+b+j)%2==0]
    features = [(0,0,5),(0,1,0),(0,1,1),(0,1,2),(0,1,6),(1,0,0),
                (1,0,2),(1,0,4),(1,1,0),(1,1,1),(1,1,3),(1,1,5)]
    singletons = [(0,1,5),(1,1,2)]
    matrix = [[(-3)**(a*u+b*v)*physical(j,k) for u,v,k in features]
              + [int((a,b,j)==entry) for entry in singletons] for a,b,j in sectors]
    odd_fiber_weights = [3,3,1,-15]
    target = [odd_fiber_weights[j//2] if a==b==1 else 0 for a,b,j in sectors]
    multipliers = unique_solution(matrix,target)
    for (u,v,k), weight in zip(features,multipliers):
        forced_zero = (k==0 and (u or v)) or (k==1 and v)
        assert forced_zero or weight >= 0
    assert all(v>=0 for v in multipliers[len(features):])
    numerators = (37,28,48,1,9,2,2,1)
    left = 105*numerators[7]
    right = 3*numerators[1]+9*numerators[3]+5*numerators[5]
    assert (left,right)==(105,103)
    assert F(left-right,128)==F(1,64)
    print("Fourteen exact rows certify 105 p7 <= 3 p1 + 9 p3 + 5 p5.")
    print("Excluded profile: 105/128 > 103/128. Gap = 1/64.")
    return multipliers


if __name__ == "__main__":
    verify()
