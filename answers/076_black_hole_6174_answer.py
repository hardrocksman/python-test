"""
参考答案 · 第 076 题 数字黑洞 6174
难度：★★☆ ｜ 考查点：模拟 · 经典

思路：思路：3524 → 3087 → 8352 → 6174，3 步。f"{n:04d}" 补齐前导零（如 3087 排出的小数 0378）。sorted 按字符排序正好得到数字序——它能用是因为「0 < 1 < 2…」字符序与数值序一致。
"""
n = int(input("输入一个四位数（各位不完全相同）："))
steps = 0
while n != 6174:
    s = f"{n:04d}"
    big = int("".join(sorted(s, reverse=True)))
    small = int("".join(sorted(s)))
    n = big - small
    steps = steps + 1
    print(big, "-", small, "=", n)
print("经过", steps, "步掉进黑洞")
