"""
参考答案 · 第 034 题 质数检查员
难度：★★☆ ｜ 考查点：标志变量 · break

思路：思路：「假设是，找出反例」——标志变量模式。进阶：检查到 √n 就够了，range(2, int(n**0.5) + 1)，想明白为什么。
"""
n = int(input("判断哪个数："))
is_prime = True
for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break
if is_prime:
    print(n, "是质数")
else:
    print(n, "不是质数")
