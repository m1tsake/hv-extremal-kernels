# Extremal nonnegative positive-definite kernels after the Hinrichs–Vybíral counterexample

[简体中文](README.zh-CN.md) · **Research draft / 研究草稿 · 2026-12-07**

这里记录一项 AI 辅助的数学探索。我们从 Hinrichs–Vybíral 猜想的已知反例出发，研究布尔群上取正负一系数时，归一化二次型能有多小。仓库附有偶数规模的证明稿和可复现的精确核验。

This AI-assisted project grew out of the known counterexample to the Hinrichs–Vybíral conjecture. We ask how small the normalized quadratic form can be on Boolean groups with coefficients in $\{-1,+1\}$. The repository contains a proof draft for even sizes and reproducible exact checks.

Jan Vybíral published the original eight-point counterexample in September 2026. His paper credits Vladimir Lotoreichik with finding it using ChatGPT. [Original counterexample](https://arxiv.org/html/2609.21733v1) · [Sources and research disclosure](research/prior_work_and_disclosure.md)

## Problem and main result

For a normalized nonnegative positive-definite kernel f on an abelian group, sample points x_i and real coefficients c_i with nonzero sum, consider

$$R=\frac{\sum_{i,j}c_i c_j f(x_i-x_j)}{(\sum_i c_i)^2}.$$

The original conjecture asserted $R\ge 1/n$ for continuous $f$ on $\mathbb R^d$. In this project, $M_n$ denotes the infimum of $R$ over Boolean groups (abelian groups of exponent dividing two), all sample points, admissible $f$, and $c_i\in\{-1,+1\}$ with nonzero sum. The main result is

$$M_{2m}=\frac{m-1}{2^{m+1}-4},\qquad m\ge2.$$

The minimum is attained with coefficient sum four. The proof treats $m\ge64$ analytically and checks $2\le m\le63$ by exact integer arithmetic, including 339,511 sign configurations for the Fourier certificate. The two-point case has $M_2=1/2$. The exact minimum for arbitrary real coefficients or general groups remains open in these notes. A separate supplementary argument derives $M_n\sim 1/n^2$ along odd $n$. The project has yet to undergo peer review, and priority remains unverified. Corrections and references to related work are welcome. [Main proof draft](proofs/even_boolean_optimum.md) · [Supplementary derivations](proofs/supplementary_results.md)

## Contents

| Path | Contents |
|---|---|
| [README.zh-CN.md](README.zh-CN.md) | 中文说明、结果索引 |
| [proofs/even_boolean_optimum.md](proofs/even_boolean_optimum.md) | Complete main proof draft in Chinese, including analytic and computational parts |
| [proofs/supplementary_results.md](proofs/supplementary_results.md) | Intermediate arguments, including dimension reduction, spectral bounds, restricted lower bounds and odd-size asymptotics |
| [research/exploration_log_zh.md](research/exploration_log_zh.md) | Chronological mathematical record including superseded claims and unsuccessful searches; no chat transcript |
| [research/prior_work_and_disclosure.md](research/prior_work_and_disclosure.md) | Prior work, attribution, AI assistance, limitations |
| [research/results_index.md](research/results_index.md) | Inventory and evidence status of the results |
| [code/](code/) | Exact verifiers and reproducible computations |
| [results/](results/) | Actual outputs from the packaging run |

## Reproduce

Use Python 3.10+ (3.11+ recommended). From repository root:

```sh
python code/verify_even_boolean.py
python code/verify_constructions.py
python code/check_saved_certificates.py
python code/krawtchouk_family.py --d 64 --r 16
python code/krawtchouk_family.py --d 400 --odd
python -m pip install -r requirements.txt
python code/verify_small_boolean.py
```

The first five commands use only the standard library and exact integer or rational arithmetic. The last script uses SciPy to find candidates and `Fraction` to verify primal and dual feasibility and equality of their objectives. The 41 saved primal and dual certificates cover all coefficient counts for $2\le n\le12$ and can be checked with `check_saved_certificates.py` alone. The saved primal masses are for the reduced LP. To lift a solution to the full cube, distribute each mass uniformly across the product of the two corresponding Hamming layers, then average the distribution with its global sign reversal. Run Python with assertions enabled because the verifiers use them to check the certificates.

## License

The scripts in `code/` are licensed under [GPL-3.0-only](LICENSE). The original prose, proof notes and generated result files are available under [CC BY 4.0](LICENSE-CC-BY-4.0.txt) where copyright or similar rights apply. Third-party material remains subject to its original terms. [CC BY 4.0 online](https://creativecommons.org/licenses/by/4.0/)
