"""
参考答案 · 第 028 题 阶乘计算器
难度：★☆☆ ｜ 考查点：for · 累乘

思路：思路：累乘起点必须是 1——任何数乘 0 都是 0。这是累加与累乘的关键区别：起点要选「不影响结果的那个数」。
"""
n = int(input("计算几的阶乘："))
result = 1
for i in range(1, n + 1):
    result = result * i
print(n, "! =", result)
