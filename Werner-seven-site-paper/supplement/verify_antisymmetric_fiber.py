"""Integer separator for the odd local-swap weights of a seven-qutrit code.

Assume a rank-two projector whose code corrects two known erasures. From
one erased qutrit's antisymmetric fiber form an isometry from a gauge and
a logical qubit to the six remaining qutrits. Its normalized pure Choi
state has sector weights Q[a,b,j] for gauge, logical and physical swaps.
Only sectors with a+b+j even occur. Its nonnegative Pauli-Weyl correlation
norms H[g,l,k] vanish for any nonidentity reference string when k=0,
and for a nontrivial logical reference when k=1. We verify an integer
dual certificate for 17936 q_6 <= 2483 + 1732 q_2, q_j=16 Q[1,1,j].
The ambient odd-sector inequality is homogeneous and needs no division.
"""
from fractions import Fraction
from math import comb


def physical_coefficient(j, k):
    """[x^k] (1+2x)^(6-j)(1-4x)^j."""
    return sum(comb(j,s)*(-4)**s*comb(6-j,k-s)*2**(k-s)
               for s in range(max(0,k-6+j), min(j,k)+1))


def reference_coefficient(traceless, antisymmetric):
    return -3 if traceless and antisymmetric else 1


def verify():
    dual_correlations = {
        (0,0,5):5373, (0,1,2):8104, (0,1,6):104,
        (1,0,2):16200, (1,1,0):18756, (1,1,5):807,
        (0,1,0):-362300, (0,1,1):-48800,
        (1,0,0):-668412, (1,1,1):-20784,
    }
    dual_probabilities = {(0,0,6):31857408, (0,1,3):2571264}
    for (g,l,k), coefficient in dual_correlations.items():
        assert coefficient >= 0 or (k == 0 and (g or l)) or (k == 1 and l)
    assert min(dual_probabilities.values()) >= 0
    for a in (0,1):
        for b in (0,1):
            for j in range((a+b)%2, 7, 2):
                lhs = 324*(2483 + 1732*16*int((a,b,j)==(1,1,2))
                           - 17936*16*int((a,b,j)==(1,1,6)))
                rhs = dual_probabilities.get((a,b,j),0)
                for (g,l,k), coefficient in dual_correlations.items():
                    rhs += (coefficient * reference_coefficient(g,a)
                            * reference_coefficient(l,b) * physical_coefficient(j,k))
                assert lhs == rhs
    p = [Fraction(v,128) for v in (37,28,48,1,9,2,2,1)]
    assert 108171*p[7] - 2483*p[1] - 12645*p[3] - 12415*p[5] == Fraction(293,32)
    print('fourteen joint-swap coefficient identities verified; nonphysical profile violation = 293/32')


if __name__ == '__main__':
    verify()
