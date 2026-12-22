"""Exact checks on the real crossings of the polynomial discs.

Only the finite algebra is tested. See PC141_Spin_Two.tex for the
general argument, holomorphic continuation and spectral application.
"""
from fractions import Fraction as F


def plus(*parts):
    ans = {}
    for scale, part in parts:
        for j, a in part.items():
            ans[j] = ans.get(j, F(0)) + scale * a
    return {j: a for j, a in ans.items() if a}


def cos_times(s):
    # cos(theta) sin(j theta) = [sin((j+1)theta) + sin((j-1)theta)]/2.
    return plus((F(1, 2), {j + 1: x for j, x in s.items()}),
                (F(1, 2), {j - 1: x for j, x in s.items() if j > 1}))


def require(ok, n):
    if not ok:
        raise AssertionError(f"Identity failed at n={n}")


def run():
    s = {2: F(1)}
    for n in range(129):
        cs = cos_times(s)
        next_s = cos_times(cs)
        p = plus((-1, s))
        q = plus((F(3, 2), cs), (F(-1, 2), cos_times(next_s)))
        require(all(j > 0 and j % 2 == 0 for j in p), n)
        require(all(j > 0 and j % 2 == 1 for j in q), n)
        p1, q1 = sum(p.values()), sum(q.values())
        pi = sum((-1)**(j//2)*a for j, a in p.items())
        qi_im = sum((-1)**((j-1)//2)*a for j, a in q.items())
        require(pi > 0 and qi_im == 0 and p1 < 0 and q1 > 0, n)
        ratio = (p1 + q1) / pi
        require(ratio == F(2*n + 1, 4*n + 8), n)
        if n in (0, 1, 2, 4, 8, 16, 32, 64, 128):
            print(f"n={n:3d}  (P(1)+Q(1))/P(i) = {ratio}")
        s = next_s
    print("All parity, sign, zero and ratio tests passed at n=0,...,128.")


if __name__ == "__main__":
    run()
