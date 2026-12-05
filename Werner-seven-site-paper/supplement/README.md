# 七副本候选的精确判决

在解压后的目录运行 `python run_all.py`。验算只用 Python 标准库。

- verify_projector_odd_cut.py 用十四行有理消元证明 105p₇ ≤ 3p₁+9p₃+5p₅ 并核对原候选的违反量。
- verify_antisymmetric_fiber.py 用另一组整数系数验证同一候选也违反更细的概率不等式。
- verify_joint_residual.py 验证另一组七位置形式数据及其单、双位置条件概率表。
- verify_nested_fiber.py 检验连续两次反对称测量的条件。主程序核对该检验与上一项使用的第一层表相同。

完整物理假设、同一二维投影导出条件编码的方法和由此推出的 Schmidt 数下界见随包研究笔记。
