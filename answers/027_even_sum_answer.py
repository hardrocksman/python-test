"""
参考答案 · 第 027 题 偶数账本
难度：★☆☆ ｜ 考查点：for · 步长

思路：思路：range(2, 101, 2) 直接踩着偶数走。答案：50 个，和 2550。也可以写成 range(1, 101) 里用 if i % 2 == 0 挑选——两种都试试。
"""
total = 0
count = 0
for i in range(2, 101, 2):
    total = total + i
    count = count + 1
print("偶数共", count, "个，和是", total)
