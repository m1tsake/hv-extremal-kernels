# Hinrichs–Vybíral 猜想反例之后：非负正定核的极值

[English](README.md) · **研究草稿 · 2026-12-07**

这个仓库记录一项 AI 辅助的数学探索。Hinrichs–Vybíral 猜想断言，在欧氏空间中，连续、非负、满足 $f(0)=1$ 的正定函数所生成的 $n$ 点核矩阵，其归一化二次型至少为 $1/n$。Jan Vybíral 于 2026 年 9 月公开了七维、八点反例，论文致谢注明反例由 Vladimir Lotoreichik 借助 ChatGPT 找到。 [原反例](https://arxiv.org/html/2609.21733v1) · [来源与研究披露](research/prior_work_and_disclosure.md)

我们从这个反例出发，把问题限定在布尔群和正负一系数上。对采样点 $x_i$ 和系数 $c_i$，归一化二次型为

$$R=\frac{\sum_{i,j}c_i c_j f(x_i-x_j)}{(\sum_i c_i)^2}.$$

设 $M_n$ 为 $n$ 点的 $R$ 在这个模型中的下确界，系数和要求非零。偶数规模的结果是

$$M_{2m}=\frac{m-1}{2^{m+1}-4},\qquad m\ge2.$$

系数和为 4 的构造可以达到这个值，两个点的情形单独给出 $M_2=1/2$。证明对 $m\ge64$ 作解析推导，对 $2\le m\le63$ 作精确整数核验，其中傅里叶证书检查了 339,511 个符号配置。奇数规模的补充推导给出 $M_n\sim 1/n^2$，任意实系数或一般群上的精确极值仍待研究。稿件尚未经同行评审，结果的优先权也有待查证。欢迎指出证明中的疏漏或提供相关文献。 [偶数规模证明稿](proofs/even_boolean_optimum.md) · [补充推导](proofs/supplementary_results.md)

## 复现

使用 Python 3.10 或更新版本，在仓库根目录运行以下命令。核验程序依赖断言，请保留 Python 的默认设置。

```sh
python code/verify_even_boolean.py
python code/verify_constructions.py
python code/check_saved_certificates.py
```

这三项只需要 Python 标准库。第三项核验 2 至 12 点的 41 组原始与对偶证书。从头求解小规模线性规划以及复算谱构造的命令见英文说明。 [完整复现命令](README.md#reproduce) · [成果索引](research/results_index.md) · [探索记录](research/exploration_log_zh.md)

## 许可

`code/` 下的脚本采用 [GPL-3.0-only](LICENSE)。本项目原创文档、证明笔记和生成的结果文件，在适用著作权或类似权利时采用 [CC BY 4.0](LICENSE-CC-BY-4.0.txt)。第三方材料沿用各自的许可。 [CC BY 4.0 官方说明](https://creativecommons.org/licenses/by/4.0/)
