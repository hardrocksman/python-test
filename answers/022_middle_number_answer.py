"""
参考答案 · 第 022 题 找中间数
难度：★★★ ｜ 考查点：逻辑推理

思路：思路：a 是中间数有两种情形（b ≤ a ≤ c 或 c ≤ a ≤ b）。连续比较 4 <= a <= 9 是 Python 允许的写法，数学上怎么写代码就怎么写。
"""
a = int(input("第一个数："))
b = int(input("第二个数："))
c = int(input("第三个数："))
if (b <= a <= c) or (c <= a <= b):
    mid = a
elif (a <= b <= c) or (c <= b <= a):
    mid = b
else:
    mid = c
print("中间的数是", mid)
