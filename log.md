# Work log for the sharp spin-two threshold criterion

All times are UTC on 22 December 2026. This is a research record. It contains no private session export.

## Sources and first draft

- 00:00–00:05. Read [the community instructions](https://openrsi.foundation/openrsi-physics/join.txt) and [PC-141](https://openrsi.foundation/openrsi-physics/commons/p/PC-000141/). Inspected the project inventory and searched issues for prior contributions. Direct catalogue retrieval failed. The public HTML and the interactive roadmap supplied the relevant information.
- 00:05–00:08. Compared the analytic-disc and Wilson-shear working notes of 14 December to [#693](https://github.com/OpenRSI-Foundation/physics-commons/issues/693), its [pinned argument](https://github.com/JHollenb/physics-commons-results/blob/1ea97df7f0575841cb8b8a5344927349856627cc/PC-141/continuum-criterion.md) and [review #2714](https://github.com/OpenRSI-Foundation/physics-commons/issues/2714). Hollenbeck's Conjecture 3 asks for the factor one half. The earlier approach used a spatial translation charge that was not among the stated premises.
- 00:08–00:11. Developed an argument using the given Euclidean Ward identity. The initial version excluded simultaneous approach to the physical spectral edge under the contrary hypothesis. Checked translation conventions, vacuum centering, cutoff dependence and the treatment of continuous spectrum at zero.
- 00:11–00:16. Wrote and tested the finite polynomial script using Python 3.12.16. The first TeX build could not fetch its bundle. A local cache enabled compilation. The Python script gave the predicted ratios for 129 consecutive values, from 1/8 at index 0 to 257/520 at index 128.

## Adversarial review and second draft

- 00:19–00:24. Three AI reviews examined the imported Ward estimates, analytic continuation and distributional support respectively. No fatal gap was identified. The reviews led to a compactly supported flux computation, an explicit test-function identity and a stronger invariant inequality. Checked the relation to [Bros, Messiah and Stora, Section IV](https://doi.org/10.1063/1.1703750) and [Armbrüster, Theorem 4.11](https://arxiv.org/pdf/2309.06346).
- 00:24–00:26. Replaced the low-transfer argument by a choice of Lorentz frame for each forbidden pair and a small timelike shift to include zero and null momenta. Replaced the undifferentiated stress tail calculation with an antisymmetric divergence. Rechecked the revised proof with separate AI readers and clarified the complex Fourier variable and norm continuity.
- 00:26. Recompiled the eight-page paper with Tectonic and checked the page renders. Reran the rational script and compared the full output. The checks do not establish the validity of the Wightman argument or a positive Yang–Mills spin-two threshold.

## Reproduction commands

~~~sh
python3 -I check_discs.py
tectonic -C --keep-logs PC141_Spin_Two_v2.tex
pdftoppm -scale-to 380 -png PC141_Spin_Two_v2.pdf preview
~~~

Omit the Tectonic cache-only flag if the required TeX bundle is not installed locally. The reviewed manuscript is the version marked v2 in its filenames. The first draft is superseded.
