"""
参考答案 · 第 083 题 棋盘上的麦粒
难度：★☆☆ ｜ 考查点：指数 · 模拟

思路：思路：18446744073709551615 粒——约 1844 亿亿。Python 的整数不会「装不下」，换 C 语言用普通变量早就溢出了，这就是大整数能力。
"""
total = 0
grain = 1
for cell in range(1, 65):
    total = total + grain
    grain = grain * 2
print("麦粒总数：", total)
