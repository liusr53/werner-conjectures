# 三能级 Werner 端点的纯度与矩判据

2026 年 11 月 26 日　研究笔记

问题是三能级 Werner 态在参数 \(-1/2\) 处是否对每个有限副本数都不可蒸馏。下面的等价关系容许跨副本纠缠的任意局部编码。四副本的任意两比特局部滤波满足纯度界，五副本的任意两比特正交压缩满足 CHSH 不等式。全副本端点及四、五副本端点本身仍待证明。

## 1. 从任意负期望到等 Schmidt 系数

记 \(F\) 为交换两方三能级的算符，\(\Omega=\sum_{i=0}^2|ii\rangle\)，并取
\[
 K=I-F/2,\quad W=K^{\Gamma_B}=I-|\Omega\rangle\langle\Omega|/2,\quad H_n=W^{\otimes n}.
\]
物理态是 \(K/\operatorname{Tr}K\)。端点命题是 \(\langle x,H_n x\rangle\ge0\) 对所有 \(n\) 和所有 Schmidt 秩至多二的 \(x\) 成立。[有限副本蒸馏判据](https://doi.org/10.1103/PhysRevA.61.062313)

在 \(x\) 的 Schmidt 基中写 \(u=a\otimes b,\ v=c\otimes d\)，其中 \(a,c\) 正交归一，\(b,d\) 也正交归一。\(H_n\) 在这两个乘积向量上的对角元均至少为 \(2^{-n}\)。这是因为对乘积向量，部分转置等价于将 Bob 的向量共轭，而 \(K^{\otimes n}\succeq 2^{-n}I\)。所以该二维压缩有负特征值当且仅当行列式为负。令
\[
 z=(u\otimes v-v\otimes u)/\sqrt2 .
\]
直接展开可得
\[
 \langle z,H_{2n}z\rangle=
 \langle u,H_nu\rangle\langle v,H_nv\rangle-|\langle u,H_nv\rangle|^2 .
\]
按 Alice、Bob 重排后，两项的 Alice 向量为 \(a\otimes c,c\otimes a\)，Bob 向量为 \(b\otimes d,d\otimes b\)。两侧均正交。因此任意 \(n\) 副本反例都给出一个 **恰好 \(2n\) 副本且 Schmidt 系数均为 \(1/\sqrt2\)** 的反例。反向蕴含由见证的秩直接得到。此处的量词是所有有限 \(n\)。

## 2. 把问题改写成局部纯度，并放大任何反例

任取等距嵌入 \(U,V:\mathbb C^2\to(\mathbb C^3)^{\otimes N}\)。以
\[
 S=(U\otimes V)^\dagger K^{\otimes N}(U\otimes V),\qquad \rho=S/\operatorname{Tr}S
\]
表示压缩后的两比特态。对所有嵌入与所有两比特最大纠缠态取最大重叠，记为 \(f_N\)。部分转置作用于一个两比特最大纠缠投影后，得到 \(I_4/2-P\)，其中 \(P\) 也是最大纠缠投影。Bob 侧的共轭嵌入仍属于允许的嵌入。因此第 1 节说明，只要某份数有反例，就存在有限 \(N\) 使 \(f_N>1/2\)。反之，\(f_N>1/2\) 给出等 Schmidt 系数反例。共同选用 \(|0\rangle,|1\rangle\) 编码时，单份压缩的单态保真度恰为 \(1/2\)。增加一个固定的 \(|0\rangle_A|1\rangle_B\) 不改变压缩矩阵，故 \(f_N\) 单调且至少为 \(1/2\)。

**放大估计。** 设某个 \(N\) 的一个压缩态与标准 Bell 态的重叠为 \(f>1/2\)，局部基已作调整。取 \(m\) 组，令 \(L=2^m\)。\(\rho^{\otimes m}\) 与 \(L\) 维最大纠缠态的重叠为 \(f^m\)。按 Haar 测度对 \(T\otimes\bar T\) 作平均得到
\[
 f^m P_L+b(I-P_L),\qquad b=(1-f^m)/(L^2-1),
\]
其中 \(P_L\) 为归一化最大纠缠投影。两侧同时保留前两个基向量，\(P_L\) 被压缩为 \((2/L)P_2\)。平均后的成功分支具有 Bell 失真
\[
 \frac{3b}{2f^m/L+(4-2/L)b}\ \le\ 2(2f)^{-m}.
\]
归一化后的平均保真度是以各分支成功率为权重的平均数。因此至少有一个确定的 \(T\) 达到这个保真度。该分支仅使用局部酉和正交投影，与初始嵌入复合后仍是每侧一个二维等距嵌入。整个估计适用于任意选定的初始压缩态。各向同性平均和保真度蒸馏都有已知理论来源。[Horodecki 与 Horodecki](https://doi.org/10.1103/PhysRevA.59.4206)；[Bennett 等](https://arxiv.org/abs/quant-ph/9511027)；[蒸馏与渐近 Bell 违反的联系](https://doi.org/10.1103/PhysRevLett.97.050503)

**纯度判据。** 全副本端点等价于对每个 \(N,U,V\) 均有
\[
                 2\operatorname{Tr}\rho^2
                 \le \operatorname{Tr}\rho_A^2+\operatorname{Tr}\rho_B^2. \tag{1}
\]
若端点成立，所有两比特压缩均有正部分转置，继而可分。对任意可分态 \(\sum_i p_i\,\alpha_i\otimes\beta_i\)，将纯度展开，用 \(0\le\operatorname{Tr}(\beta_i\beta_j)\le1\) 得 \(\operatorname{Tr}\rho^2\le\operatorname{Tr}\rho_A^2\)，另一方同理。反方向，若有一个反例，上面的放大使压缩态任意接近纯 Bell 态。在纯 Bell 态上，(1) 的左侧为 2，右侧为 1。

也可以给出有限阈值。令 \(C_{ij}=\operatorname{Tr}[\rho(\sigma_i\otimes\sigma_j)]\)，其中 \(\sigma_i\) 为三个 Pauli 矩阵。Pauli 展开给出
\[
 2\operatorname{Tr}\rho^2-\operatorname{Tr}\rho_A^2-\operatorname{Tr}\rho_B^2
   =(\|C\|_F^2-1)/2 .
\]
标准 Bell 保真度满足 \(4f-1=C_{xx}-C_{yy}+C_{zz}\le\sqrt3\,\|C\|_F\)。所以 \(f>(1+\sqrt3)/4\) 已足以违反 (1)。对单个压缩，最大 Bell 重叠超过 \(1/2\) 的充要条件是 \(\|C\|_*>1\)。这也是已知的两比特标准隐形传态阈值。[Horodecki 等](https://doi.org/10.1016/0375-9601(96)00639-1)

上述放大还给出一个较宽松的充分目标。若猜想为假，则存在 \(c>0\) 使所有充分大的 \(N\) 都有 \(1-f_N\le e^{-cN}\)。这是将 \(mN_0\) 的估计用单调性推广到相邻整数的结果，其中 \(N_0\) 是某个初始反例的份数。只要能在一个无界的副本数序列上证明 \(1-f_N\) 有次指数下界，就足以证明原猜想。

## 3. 纯度不等式的四副本证明

可用一个有余量的估计直接证明 (1)。一般地，若 \(S\succeq d I_4\)、\(t=\operatorname{Tr}S\)，且 \(S^{\Gamma_B}\succeq-\varepsilon I_4\)，则
\[
 \operatorname{Tr}S_A^2-\operatorname{Tr}S^2
       \ \ge\ (d-\varepsilon)t+4d\varepsilon . \tag{2}
\]
证明用到两比特恒等式 \(R_A=S_A\otimes I-S=(I\otimes\sigma_y)S^{\Gamma_B}(I\otimes\sigma_y)\)，从而 \(R_A\succeq-\varepsilon I\) 且 \(\operatorname{Tr}R_A=t\)。在 \(\operatorname{Tr}(S R_A)\) 中将 \(S=dI+(S-dI)\) 代入即可。两因子均为半正定时乘积的迹非负，推导不要求交换性。交换两方也得到 (2)，因为两个部分转置互为全转置。

在 \(N=4\)，可取 \(d=1/16\) 与 \(\varepsilon=21/4979\)。后者来自已公开的四副本内点证书。在 \(t_0=4979/10000\) 上，\((I-t_0|\Omega\rangle\langle\Omega|)^{\otimes4}\) 对 Schmidt 秩至多二的向量非负。置 \(g=(1/2)/t_0\)，按命中 Bell 投影的数目 \(j=0,\ldots,4\) 核对
\[
 (-1/2)^j-g(1-3t_0)^j+(g-1)\ge0 .
\]
因此在端点统一获得下界 \(-(g-1)=-21/4979\)。任意两比特压缩的部分转置是 \(H_4\) 在 \(U,\bar V\) 上的压缩，其每个逻辑向量嵌入后 Schmidt 秩均至多二。这里引用 Tomar 的公开内点结果，验证程序复核了五个谱值和随后用到的有理不等式，未独立重算原始半正定规划证书。[Tomar 的预印本及公开材料](https://doi.org/10.5281/zenodo.23992387)

由于 \(1/16>21/4979\)，双方的 (2) 都严格为正。还能将结论推广到输出为两个比特的**任意局部滤波**，容许非等距和奇异滤波。任意这样的滤波都可先做二维压缩，再作用两个 \(2\times2\) 矩阵 \(A,B\)。记输出为 \(T=(A\otimes B)S(A\otimes B)^\dagger\)，令 \(X=A^\dagger A,\ Y=X\otimes I\)。二阶伴随矩阵恒等式给出
\[
 \operatorname{Tr}T_A^2-\operatorname{Tr}T^2
   =|\det B|^2\operatorname{Tr}(S Y R_A Y).
\]
具体而言，对可逆的 \(B\)，单比特映射 \(r(M)=\operatorname{Tr}(M)I-M\) 满足 \(r(BMB^\dagger)=|\det B|^2 B^{-\dagger}r(M)B^{-1}\)。代入迹并循环移项即可，奇异情形用连续性。又因 \(\operatorname{Tr}_B R_A=\operatorname{Tr}_B S=S_A\)，
\[
 \operatorname{Tr}(SYR_A Y)\ \ge\
 (d-\varepsilon)\operatorname{Tr}(X^2 S_A)+\varepsilon d\,\operatorname{Tr}(Y^2)\ge0 .
\]
第一步对 \(S-dI\succeq0\) 使用 \(YR_A Y\succeq-\varepsilon Y^2\)。交换双方得到另一侧的纯度界。归一化时两边除以同一成功率的平方。

**推论。** 四副本经任意这类局部滤波后，成功分支都满足 \(\|C\|_F^2\le1\)，因而不能违反 CHSH 不等式。两比特最优 CHSH 值超过 2 需要 \(C\) 的两个最大奇异值的平方和超过 1。这里控制了三者的平方和。该结论仍允许四副本端点本身存在微弱的负部分转置压缩。[Horodecki 等的 CHSH 判据](https://doi.org/10.1016/0375-9601(95)00214-N)

**五副本的正交压缩。** 设任意两比特正矩阵满足 \(S\succeq dI,\ S^{\Gamma_B}\succeq-\varepsilon I\)，\(d>0\)。若 \(\varepsilon/d\le1+2\sqrt2\)，则归一化后的 \(S\) 不能违反 CHSH。证明时先作局部酉，使实关联矩阵 \(C\) 成为带符号的对角形，再做双边 Pauli 平均。该平均保留整个 \(C\) 及两个谱下界。得到的 Bell 对角矩阵的权重记为 \(p_1,\ldots,p_4\)，令 \(p_1\) 最大。若 \(p_1\le\sum_{i>1}p_i\)，则该态可分。否则
\[
 e=p_1-\sum_{i>1} p_i\in(0,2\varepsilon],
\]
因为其部分转置的最小本征值是 \(-e/2\)。将权重分成
\[
 (3d+e,d,d,d)
 \quad+\quad
 \left(\sum_{i>1}(p_i-d),\,p_2-d,\,p_3-d,\,p_4-d\right).
\]
第二项非负且最大权重等于其他三项之和，归一化后可分（该项为零时直接省去）。第一项归一化后，三个关联奇异值都等于 \((2d+e)/(6d+e)\)。在上述假设下，其两个最大奇异值的平方和至多为 1。两项的凸混合也满足每一条 CHSH 不等式。

Tomar 的五副本三能级内点为 \(t_0=47/100\)。与四副本同样逐一核对 \(j=0,\ldots,5\) 的谱值，得到 \(\varepsilon=3/47\)。物理态给出 \(d=1/32\)，故 \(\varepsilon/d=96/47<1+2\sqrt2\)。五副本结论覆盖任意两方的二维正交压缩。一般非等距滤波会改变此处使用的谱余量，本段的证明没有覆盖它们。[五副本内点证书](https://doi.org/10.5281/zenodo.23992387)

## 4. 两个直接证明尝试卡在哪里

1. 将 \(K=\tfrac12 I+P_-\) 按局部反对称投影展开，期望对每一项分别证明纯度界。在单副本、双方同一个二维平面上，单独的 \(P_-\) 压缩为纯单态，立即违反 (1)。任何走这一展开的证明都必须利用项与项之间的贡献。
2. 试图仅靠 \(K^{\otimes N}\) 的最小、最大本征值阻止保真度放大。所有压缩的本征值处于 \([2^{-N},(3/2)^N]\)，这只推出 \(1-f_N\ge3/(3^N+3)\)。即使再用乘积向量期望至多 1 这个约束，抽象两比特矩阵 \(2^{-N}I_4+P_{\rm Bell}\) 仍同时满足这些界，其归一化 Bell 失真却是 \(3/(2^N+4)\)。它是谱约束的反例，并未被实现为 Werner 压缩。另一项精确核对是双方重复编码 \(|0^N\rangle,|1^N\rangle\)。此时 \(C\) 的奇异值为 \((1,1,2^N-1)/(2^N+1)\)。核范数恒等于 1，平方和趋于 1。
3. 对一般双边量子态，试图从一副本最优 Bell 保真度不超过 \(1/2\) 直接归纳到两副本，会遇到明确反例。取 \(\tau=\tfrac45|01\rangle\langle01|+\tfrac15|\Phi^+\rangle\langle\Phi^+|\)。其 Pauli 关联对角线为 \((1/5,-1/5,-3/5)\)，最大 Bell 保真度为 \(2/5\)。两侧却都只需在 \(\tau^{\otimes2}\) 中保留 \(|01\rangle,|10\rangle\)。这时非零压缩为 \(\tfrac1{50}|\Phi^+_{\rm logical}\rangle\langle\Phi^+_{\rm logical}|\)，归一化保真度恰为 1。故一个使用保真度作归纳的证明必须利用 Werner 态所特有的张量结构。

## 5. 全 Haar 矩判据

令 \(D=3^n\)，\(s=2D\)，\(\mathcal T(X)=\operatorname{tr}(X)I-X/2\)。对 \(\mathbb C^2\otimes\mathbb C^D\) 上的 Haar 单位向量 \(\psi=\sum_a |a\rangle x_a\)，记
\[
 Z_\psi=(\mathrm{id}_2\otimes\mathcal T^{\otimes n})(|\psi\rangle\langle\psi|),
 \qquad R_{k,n}=s^{-1}\mathbb E\operatorname{Tr}(I-Z_\psi)^k .
\]
取 \(V|a\rangle=\bar x_a\) 则 \(Z_\psi=(V^\dagger\otimes I)H_n(V\otimes I)\) 且 \(\|V\|\le1\)，故 \(-I/2\preceq Z_\psi\preceq I\)。任一秩二见证均可通过这类压缩再测试 Bob 与辅助二能级得到，尺度为正。固定 \(n\) 的端点等价于所有 \(\psi\) 的 \(Z_\psi\succeq0\)。

令 \(z_n=\min_\psi\lambda_{\min}(Z_\psi)\)，\(M_n=1-z_n\)。有 \(z_n\le0\)（取一个辅助分量为零），添上 \(|0\rangle_A|1\rangle_B\) 保持原测试值，故 \(z_n\) 单调不增。下面是所有整数 \(k\ge1\) 的双边界
\[
 \frac{M_n^k}{s\binom{s+k-1}{k}}\le R_{k,n}\le M_n^k. \tag{3}
\]
取使联合极小值达到的 Bob 测试向量 \(\beta\)。对固定的 \(\beta\)，\(1-\langle\beta,Z_\psi\beta\rangle\) 在单位球上是正半定二次型，其最大本征值为 \(M_n\)。若相应单位本征向量为 \(w\)，则该二次型至少为 \(M_n|\langle w,\psi\rangle|^2\)。再用谱测度的 Jensen 不等式及 \(\mathbb E|\langle w,\psi\rangle|^{2k}=\binom{s+k-1}{k}^{-1}\) 即得 (3)。

设 \(k_n=n3^n\)，由 (3) 及二项式上界可得
\[
 \lim_{n\to\infty}R_{k_n,n}^{1/k_n}=1-\inf_n z_n .
\]
因此全副本端点等价于 \(R_{k_n,n}\le1\) 在无穷多个 \(n\) 上成立。若有一个有限反例，右侧严格大于 1，以后所有充分大 \(n\) 的对角矩都会超过 1。

带符号的矩 \(L_{k,n}=(5/2)^{-n}\mathbb E\operatorname{Tr}[Z_\psi(I-Z_\psi)^k]\) 也给出判据。在有限反例值 \(-\eta\) 补到 \(n\) 份后，取极小二次型本征向量的球冠，重叠平方至少 \(1-\delta\)，其中 \(\delta=\eta/[2(1+\eta)]\)。冠内 \(Z_\psi\) 有本征值不大于 \(-\eta/2\)，Haar 概率为 \(\delta^{s-1}\)。归一化前，所有正本征值贡献之和至多 \(s/(k+1)\)，该负贡献的期望至多 \(-(\eta/2)\delta^{s-1}(1+\eta/2)^k\)。当 \(k=k_n\) 时，负项最终占优。

**精确计算。** 令 \(Y=(2/5)^n Z_\psi\)，\(\gamma=(1\,\dots\, j)\)，\(\gamma_S\) 按自然循环次序置换 \(S\subseteq[j]\) 中的元素并固定其余元素。\(c(\pi)\) 表示循环数。对 \(j\ge1\)，
\[
 v_{j,\pi}=\sum_{S\subseteq[j]}(-1)^{|S|}2^{j-|S|}
      3^{c(\pi^{-1}\gamma_S)+\mathbf1_{S=\varnothing}},\qquad
 \mathbb E\operatorname{Tr}Y^j=
 \frac{\sum_{\pi\in S_j}2^{c(\pi^{-1}\gamma)}v_{j,\pi}^{\,n}}
 {s(s+1)\cdots(s+j-1)\,5^{nj}} .
\]
Haar 积分将 \(j\) 份纯态投影的平均写为全部置换除以上升阶乘。辅助二能级的迹留下 \(c(\pi^{-1}\gamma)\) 个圈。每个物理位置的映射为 \((2\operatorname{Tr}(\cdot)I-\mathrm{id})/5\)。选取恒等映射的位置集合 \(S\)，物理迹在这些位置连成 \(\gamma_S\)；若集合为空，则另有一个独立输出迹。每个自由指标圈贡献 3，且各物理位置相互独立。程序另用矩阵单位逐项展开，核对了 \(j\le4\) 的全部置换。

在 \(n=4\)，
\[
 R_{7,4}=\frac{36756706816687804831}{221556046698098196480},\qquad
 R_{324,4}\le(1+21/4979)^{317}R_{7,4}<0.630 .
\]
这个高阶上界利用第 3 节的已知内点输入。它单独不能判定四副本端点。

**低阶为什么会失效。** 把映射的系数 \(1/2\) 改成 \(b=3/5\)。单副本归一化两能级 Bell 见证对 \(I-b|\Omega\rangle\langle\Omega|\) 的期望是 \(-1/5\)。在 \(Z\) 的表述下取归一化两能级 Bell 输入，相应最小本征值为 \(-1/10\)。然而令 \(\kappa=(3-b)^n,\ h=1+8(b/(3-b))^2\)，两置换的二阶矩给出
\[
 t_2=\mathbb E\operatorname{Tr}(Z/\kappa)^2
       =\frac{2D+4h^n}{2D(2D+1)} .
\]
这里 \(Z\) 的谱包含在 \([-0.8,1]\) 中且 \(\operatorname{Tr}Z=\kappa\)。均值定理给出
\[
 \big|\kappa^{-1}\mathbb E\operatorname{Tr}[Z(I-Z)^k]-1\big|
       \le k(1.8)^{k-1}\kappa t_2 .
\]
对固定 \(k\)，甚至 \(k=o(n)\)，上界趋于零。此例明确区分了固定低阶矩与能够检出所有反例的阶数。

## 6. 消去显式副本数的有理数判据

另取 \(m=0,1,\ldots\)，概率为 \(2^{-m-1}\)。条件于 \(m\)，取四个独立向量 \(u_0,u_1,v_0,v_1\)，每个完整三元词的坐标独立、均匀取自复单位圆盘，再除以 \(\sqrt{3^m}\)。置 \(x=(u_0\otimes v_0+u_1\otimes v_1)/2,\ q=\langle x,H_mx\rangle\)，并约定 \(H_0=1\)。各向量范数至多为 1，因此 \(-1/2\le q\le1\)。任意给定份数的负见证都可以把四个因子按同一小常数缩放，放到相应乘积圆盘内部，邻域内仍满足 \(q\le-\eta\) 且概率为正。

定义 \(G_k=\mathbb E[q(1-q)^k]\)。全副本命题等价于**每个 \(k\ge0\) 都有 \(G_k\ge0\)**。而且 \(G_{k+1}=G_k-\mathbb E[q^2(1-q)^k]\) 单调不增。若全成立，支配收敛给出 \(G_k\to0\)。若有反例，负邻域贡献至多 \(-p\eta(1+\eta)^k\)，而非负区域贡献有界，故 \(G_k\to-\infty\)。

每个 \(G_k\) 都能用单份 \(W\) 的矩阵元算成有理数。展开 \(\mu_j=\mathbb E q^j\)，每项含 \(4j\) 个坐标，分别标记为四个向量的一种及是否共轭。用联合累积量的分拆公式；每一块只能含同一向量类型、同一词的坐标，且共轭与非共轭个数相等。含 \(h\) 对的一块的累积量 \(\kappa_h\) 由圆盘矩 \(1/(h+1)\) 递推得到。不同块的词可以相等。于是若分拆有 \(\ell\le2j\) 块，给每块分配一个局部三值字母，令
\[
  t_\pi=3^{-2j}\sum_{\text{全部 }3^\ell\text{ 种字母赋值}}
          \ \prod_{i=1}^j W_{a_i b_i,c_i d_i}.
\]
四个下标由第 \(i\) 项各坐标所在的块决定。矩阵元绝对值至多 1，因此 \(|t_\pi|\le1\)。各物理位置独立求和，固定 \(m\) 的贡献为 \(t_\pi^m\)，再对长度求几何级数，恰得 \(1/(2-t_\pi)\)。所以
\[
 \mu_j=4^{-j}\sum_{\text{颜色选择及允许的分拆 }\pi}
      \frac{\prod_{B\in\pi}\kappa_{|B|/2}}{2-t_\pi},\qquad
 G_k=\sum_{j=0}^k(-1)^j\binom kj\mu_{j+1}.
\]
精确值有 \(G_0=3/28,\ G_1=1246124773/14221722480\)，以及
\[
 G_2=2174080746631165451436308678136279151/
      29542816731120734784512392313691362880>0.
\]
分拆公式在 \(m=0,1\) 时的一至三次矩、在 \(m=2\) 时的前两次矩均已用直接多项式积分独立核对。第一、第二次矩还给出任意 \(m\) 的闭式。记条件于 \(m\) 的随机值为 \(q_m\)，则
\[
 \mathbb E q_m=\tfrac18(5/6)^m,\qquad
 \frac{\operatorname{Var}(q_m)}{(\mathbb E q_m)^2}
   =r_m=\tfrac13(1/3)^m+(11/75)^m-\tfrac49(3/25)^m .
\]
一侧切比雪夫不等式给出 \(\Pr(q_m\le0)\le r_m/(1+r_m)\)。该抽样对任意跨副本编码都有支撑，而抽到负值的概率仍有随 \(m\) 指数下降的上界。矩判据含无穷多个阶数，单调性给出了下降方向，缺少阻止它越过零的统一下界。

## 7. 对前次搜索的更正与证明范围

前次报告的 2,789,943 对同中心 Hamming 层并集，全部落在每个位置同一个局部二维平面的张量积中。Alice 单位置压缩后的 \(W\) 已半正定，故该搜索的现象有直接解析解释。改用中心 \(0^n,1^n\)，在 \(4\le n\le10\) 精确检查了 2,794,000 对掩码，得到 14 个等号，无负例。该搜索只说明这些特定输入的结果。本文第 1 至 5 节的等价归约及四副本纯度证明均与该搜索独立。

一般猜想仍缺少对任意跨副本二维编码的纯度界、等价的保真度渐近界，或无界副本序列的矩估计。本文中的等价关系有独立推导；蒸馏、两比特关联阈值及内点证书各有文献来源。当前未建立这些组合表述的发表优先权。
