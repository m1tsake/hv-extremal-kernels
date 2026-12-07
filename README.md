# Hinrichs–Vybíral 猜想反例之后：非负正定核的极值

**Extremal nonnegative positive-definite kernels after the Hinrichs–Vybíral counterexample**

研究草稿 / Research draft · 2026-12-07 · [纯中文说明 / Chinese-only README](README.zh-CN.md)

我们从 Hinrichs–Vybíral 猜想的已知反例出发，研究布尔群上系数只取正负一时，归一化二次型能有多小。仓库收录了偶数规模的证明草稿、精确核验代码和可复算的结果。这项探索借助了 AI，尚未经同行评审，结果的优先权仍待查证。欢迎指出疏漏或提供相关文献。

Starting from the known counterexample to the Hinrichs–Vybíral conjecture, we ask how small the normalized quadratic form can be on Boolean groups when each coefficient is $+1$ or $-1$. This repository includes a proof draft for even sizes, exact verification code, and reproducible results. The project was AI-assisted and has yet to undergo peer review. Priority remains unverified, and corrections and related references are welcome.

## 背景与主要结果 / Background and main result

原猜想断言，欧氏空间上连续、非负、满足 $f(0)=1$ 的正定函数给出的 $n$ 点归一化二次型至少为 $1/n$。Jan Vybíral 于 2026 年 9 月公开了七维、八点反例，论文致谢注明，Vladimir Lotoreichik 借助 ChatGPT 找到了这个反例。

The original conjecture asserted that a continuous, nonnegative positive-definite function on Euclidean space with $f(0)=1$ gives a normalized quadratic form of at least $1/n$ on any $n$ sample points. In September 2026, Jan Vybíral published a seven-dimensional, eight-point counterexample. His paper credits Vladimir Lotoreichik with finding it using ChatGPT.

[原反例与致谢 / Original counterexample and acknowledgment](https://arxiv.org/html/2609.21733v1) · [来源与研究披露 / Sources and research disclosure](research/prior_work_and_disclosure.md)

设采样点为 $x_i$，系数为 $c_i$，且系数和非零。归一化二次型记为 $R$。

For sample points $x_i$ and coefficients $c_i$ with nonzero sum, the normalized quadratic form is

$$R=\frac{\sum_{i,j}c_i c_j f(x_i-x_j)}{(\sum_i c_i)^2}.$$

在布尔群上，令 $M_n$ 为 $c_i\in\{-1,+1\}$ 时 $R$ 对所有合法核与 $n$ 个采样点的下确界。偶数规模可以求出精确的最小值。

Let $M_n$ be the infimum of $R$ over Boolean groups, admissible kernels, and $n$ sample points with $c_i\in\{-1,+1\}$. For even sizes, the exact result is

$$M_{2m}=\frac{m-1}{2^{m+1}-4},\qquad m\ge2.$$

例如，8 个点时最低值为 $3/28$，低于原猜想的 $1/8$。公式中的最小值可由系数和为 4 的构造达到。两个点的情形为 $M_2=1/2$。证明对 $m\ge64$ 作解析推导，对 $2\le m\le63$ 作整数核验，其中傅里叶证书检查了 339,511 个符号配置。补充推导给出奇数规模的渐近式 $M_n\sim 1/n^2$。任意实系数或一般群上的精确极值仍待研究。

For example, with eight points the minimum is $3/28$, below the conjectured $1/8$. A construction with coefficient sum four attains the formula. The two-point case gives $M_2=1/2$. The proof treats $m\ge64$ analytically and checks $2\le m\le63$ by exact integer arithmetic, including 339,511 sign configurations for the Fourier certificate. A supplementary argument gives $M_n\sim 1/n^2$ along odd $n$. The exact minimum for arbitrary real coefficients or general groups remains open in these notes.

[偶数规模证明稿 / Main proof draft](proofs/even_boolean_optimum.md) · [补充推导 / Supplementary derivations](proofs/supplementary_results.md)

## 文件 / Repository contents

| 路径 / Path | 内容 / Contents |
| --- | --- |
| [proofs/](proofs/) | 偶数规模证明稿与补充推导 / Even-size proof draft and supplementary derivations |
| [成果索引 / Results index](research/results_index.md) | 结论与对应的证明或核验材料 / Results and supporting proofs or checks |
| [探索记录 / Research log](research/exploration_log_zh.md) | 数学探索过程、早期结果和未成功的搜索 / Research history, early results, and unsuccessful searches |
| [code/](code/) · [results/](results/) | 精确核验脚本、证书和运行输出 / Exact verifiers, certificates, and run outputs |

<a name="reproduce"></a>

## 复现 / Reproduce

在仓库根目录运行以下命令。请使用 Python 3.10 或更新版本，并保留断言检查。

Run these commands from the repository root with Python 3.10 or newer and assertions enabled.

```sh
python code/verify_even_boolean.py
python code/verify_constructions.py
python code/check_saved_certificates.py
python code/krawtchouk_family.py --d 64 --r 16
python code/krawtchouk_family.py --d 400 --odd
python -m pip install -r requirements.txt
python code/verify_small_boolean.py
```

前五条命令只用 Python 标准库，第三条可直接核验 2 至 12 点的 41 组原始与对偶证书。最后一个脚本用 SciPy 从头求解小规模线性规划，再用 `Fraction` 精确核验证书。还原完整立方体上的原始分布时，先把每组概率均分到对应的两个 Hamming 层的笛卡尔积，再与整体反号后的分布取平均。

The first five commands use only the Python standard library. The third checks all 41 saved primal and dual certificate pairs for 2 to 12 points. The final script solves the small linear programs from scratch with SciPy and verifies their certificates exactly with `Fraction`. To lift a saved primal solution to the full cube, spread each probability mass uniformly across the product of the two corresponding Hamming layers, then average with the distribution obtained by reversing all signs.

<a name="license"></a>

## 许可 / License

`code/` 下的脚本采用 [GPL-3.0-only](LICENSE)。本项目原创文档、证明笔记和生成的结果文件，在适用著作权或类似权利时采用 [CC BY 4.0](LICENSE-CC-BY-4.0.txt)。第三方材料沿用各自的许可。

The scripts in `code/` are licensed under [GPL-3.0-only](LICENSE). The original prose, proof notes, and generated result files are available under [CC BY 4.0](LICENSE-CC-BY-4.0.txt) where copyright or similar rights apply. Third-party material remains subject to its original terms.
