"""
参考答案 · 第 091 题 汉诺塔
难度：★★★ ｜ 考查点：递归 · 经典

思路：思路：3 个环 7 步。把「挪 n 个环」化成「挪 n−1 个环 ×2 + 移大盘 1 步」，步数就是 2^n − 1。64 个环要移 5800 亿年——递归增长快得吓人。
"""
def hanoi(n, a, b, c):
    if n == 1:
        print(a, "->", c)
        return 1
    steps = hanoi(n - 1, a, c, b)   # 上面 n-1 个环先挪到中转柱
    print(a, "->", c)               # 最大的环直移过去
    steps = steps + 1 + hanoi(n - 1, b, a, c)  # 这一步本身 + n-1 个环再挪回大盘上
    return steps

total = hanoi(3, "A", "B", "C")
print("共", total, "步")
