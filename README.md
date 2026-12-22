# The sharp spin-two threshold criterion

Anton Ragin · Department of Physics, Imperial College London

Proposed proof of Conjecture 3 in [Jacob Hollenbeck's submission #693](https://github.com/OpenRSI-Foundation/physics-commons/issues/693). This is a conditional result for [Physics Commons PC-141](https://openrsi.foundation/openrsi-physics/commons/p/PC-000141/). It does not establish a positive spin-two threshold in continuum Yang–Mills.

[Read the paper](PC141_Spin_Two_v2.pdf) · [LaTeX source](PC141_Spin_Two_v2.tex) · [Work log](log.md)

## Result

Under (W1), (W2), (T1), (T2) and the positive stress-tensor spin-two threshold $M$ in [the original note](https://github.com/JHollenb/physics-commons-results/blob/1ea97df7f0575841cb8b8a5344927349856627cc/PC-141/continuum-criterion.md), the proposed bound on the physical gap is $\Delta\ge M/2$. The free massive scalar attains equality. The scalar channel may extend to zero.

- Section 1 rewrites the Ward flux using only the trace-adjusted curl of the stress tensor. It uses spin selection and reflection estimates from #693. See also [review #2714](https://github.com/OpenRSI-Foundation/physics-commons/issues/2714).
- Section 2 gives a direct analytic-disc proof of the required case of Jost–Lehmann–Dyson completion. For the underlying geometry see [Bros, Messiah and Stora](https://doi.org/10.1063/1.1703750) and [Armbrüster, Theorem 4.11](https://arxiv.org/abs/2309.06346).
- Section 3 shows that the invariant masses of the adjacent spectral momenta must sum to at least $M$. Their Euclidean damping then controls a total family of states. No additional Minkowski charge hypothesis is imposed.

## Reproduction

Run in this directory with Python 3.12 and Tectonic with the standard TeX bundle.

~~~sh
python3 -I check_discs.py
tectonic PC141_Spin_Two_v2.tex
~~~

The script uses only the Python standard library. Compare its output to [check_discs.txt](check_discs.txt). It verifies finite polynomial identities with rational arithmetic, including the ratio $(2n+1)/(4n+8)$ at all integers $0\le n\le128$. It does not verify the general analytic or field-theoretic proof. The manuscript and checks used substantial AI assistance from OpenAI Codex. No official checker verdict, formal verification or independent human endorsement is claimed.
