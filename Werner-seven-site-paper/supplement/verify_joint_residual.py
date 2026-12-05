"""Exact survival of one seven-site profile under the specified joint relaxation.

The auxiliary arrays certify only necessary linear constraints. The input p is
scaled by 128 and both conditional tables use the same unnormalized conventions.
This script uses only Python's standard library.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb


P = (26, 21, 51, 9, 18, 1, 1, 1)
FIBERS = {
    1: (1, (204, 287, 47, 2, 141, 39, 0, 102, 72, 6, 21, 27, 5, 7)),
    2: (27, (54310, 0, 4982, 14014, 5750, 0, 13770, 5832, 162, 3402, 2916, 270)),
}
PPT_DUAL = [
    ('0','14625/3808','0','6471/476','0','62784/595','17568/85','1559232/85'),
    ('0','981/64','0','2997/80','4959/140','783/28','6966/7'),
    ('0','22747/560','0','2243/35','0','10096/7'),
    ('0','1539/14','0','3807/35','0'), ('0','9801/35','0','0'),
    ('0','4824/7','0'), ('0','12384/7'),
]


def expand(factors):
    result = [1]
    for factor in factors:
        grown = [0] * (len(result) + len(factor) - 1)
        for i, x in enumerate(result):
            for j, y in enumerate(factor):
                grown[i+j] += x*y
        result = grown
    return result


def table(m):
    return [expand([(1,2)]*(m-j)+[(1,-4)]*j) for j in range(m+1)]


def check_code(weights, distance):
    m = len(weights)-1
    columns = table(m)
    assert min(weights) >= 0
    for k in range(m+1):
        a = sum(p*col[k] for p,col in zip(weights,columns))
        g = sum(p*col[k]*(2*(-1)**j-1) for j,(p,col) in enumerate(zip(weights,columns)))
        assert a >= 0 and g >= 0 and (k>=distance or g==0)
    if m<=3 or (m in (5,6) and distance>=2):
        assert sum(x*(-3)**j for j,x in enumerate(weights)) >= 0
    for k in range(min(m,3)+1):
        for b in range((m-k)//2+1):
            choices = combinations_with_replacement(((1,0,2),(5,-12,4)),b)
            for pairs in choices:
                for singles in combinations_with_replacement(((1,0),(1,-2)),m-k-2*b):
                    poly = expand([(1,-3)]*k + list(pairs) + list(singles))
                    assert sum(x*Q(y,comb(m,j)) for j,(x,y) in enumerate(zip(weights,poly))) >= 0


def check_fibers():
    for s,(den,nums) in FIBERS.items():
        m=7-s
        entries = [(g,l,j) for g,l,j in product(range(2),range(2),range(m+1)) if (g+l+j)%2==0]
        assert len(entries) == len(nums) and min(nums)>=0
        fiber = {idx:Q(v,den) for idx,v in zip(entries,nums)}
        for j in range(m+1):
            assert fiber[1,1-j%2,j] == (j+1)*comb(6-j,s-1)*P[j+1]
        col = table(m)
        for a,b,w in product(range(2),range(2),range(m+1)):
            value = sum(q*(-3)**(a*g+b*l)*col[j][w] for (g,l,j),q in fiber.items())
            assert value>=0
            if (w==0 and (a or b)) or (b and w<3-s):
                assert value==0
        check_code([comb(7-j,s)*P[j] for j in range(m+1)], 3-s)
        check_code([fiber[0,j%2,j] for j in range(m+1)],3-s)
        check_code([fiber[j%2,0,j] for j in range(m+1)],1)


def check_ppt_spectators():
    # For survival only, impose even the formally stronger PPT tests at k=4,5,6.
    for k,y in enumerate(PPT_DUAL):
        dual = list(map(Q,y))
        m=7-k
        assert len(dual)==m+1 and min(dual)>=0
        for t in range(m+1):
            obj = (-2)**t*sum(Q(comb(k,j)*(-3)**j*P[j+t],comb(7,j+t)) for j in range(k+1))
            ppt_column = expand([(2,1)]*(m-t)+[(4,-1)]*t)
            assert obj >= sum(q*r/3**m for q,r in zip(dual,ppt_column))


if __name__ == '__main__':
    assert sum(P)==128 and P[7]<=18*(P[3]+P[5]+P[6])
    check_code(P,3)
    check_fibers()
    check_ppt_spectators()
    energy=Q(sum(x*(-3)**j for j,x in enumerate(P)),sum(P))
    assert energy == -Q(1,2)
    print('Verified the two Choi fibers, symmetric and reference conditionings,')
    print('physical spectator cases, the three-replica cut, and 7 PPT dual certificates.')
    print('Formal endpoint energy:',energy)
