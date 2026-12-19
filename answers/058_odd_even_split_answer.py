"""
参考答案 · 第 058 题 奇偶分队
难度：★☆☆ ｜ 考查点：分组 · append

思路：思路：一个循环、两个出口。分组是数据处理最常见的动作，想想还能按什么标准分队（大于 5 / 小于 5？）。
"""
nums = [1, 6, 3, 8, 5, 2, 9, 4]
odd = []
even = []
for n in nums:
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)
print("奇数队", odd)
print("偶数队", even)
