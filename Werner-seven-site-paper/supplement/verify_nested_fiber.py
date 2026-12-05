"""Exact feasibility check for two successive antisymmetric one-site projections."""
from itertools import product
from math import comb


ROOT = (26,21,51,9,18,1,1,1)
LEVELS = [
    (204,287,47,2,141,39,0,102,72,6,21,27,5,7),
    (1667,1073,62,902,6,26,436,107,21,135,19,34,
     574,188,12,141,117,0,102,216,30,54,20,42),
]


def verify():
    previous = {(j,):value for j,value in enumerate(ROOT)}
    for depth, entries in enumerate(LEVELS,1):
        n = 7-depth
        reference_indices = list(product((0,1),repeat=depth+1))
        keys = [(*bits,j) for bits in reference_indices for j in range(sum(bits)%2,n+1,2)]
        assert len(keys) == len(entries) and min(entries) >= 0
        masses = dict(zip(keys,entries))
        for key,mass in masses.items():
            if key[0] == 1:
                j = key[-1]
                prior_key = (j+1,) if depth == 1 else (*key[1:-1],j+1)
                assert mass == (j+1)*previous[prior_key]
        for selector in reference_indices:
            for k in range(n+1):
                norm = 0
                for key,mass in masses.items():
                    j = key[-1]
                    physical = sum(comb(j,s)*(-4)**s*comb(n-j,k-s)*2**(k-s)
                                   for s in range(max(0,k+j-n),min(j,k)+1))
                    reference = (-3)**sum(a*b for a,b in zip(selector,key[:-1]))
                    norm += mass*reference*physical
                assert norm >= 0
                if depth == 1 and ((k == 0 and any(selector)) or (k == 1 and selector[-1])):
                    assert norm == 0
                if depth == 2 and k == 0 and (selector[-1] or selector == (1,0,0)):
                    assert norm == 0
        previous = masses
    assert sum(ROOT) == 128 and sum((-3)**j*x for j,x in enumerate(ROOT)) == -64
    print('both nested Choi lifts verified exactly for the profile with formal energy -1/2')


if __name__ == '__main__':
    verify()
