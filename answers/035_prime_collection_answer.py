"""
参考答案 · 第 035 题 质数收藏家
难度：★★☆ ｜ 考查点：循环嵌套判断

思路：思路：答案是 25 个。每换一个 n，标志变量必须「重新归位为 True」——忘归位是这题最常见的错误。
"""
count = 0
for n in range(2, 101):
    is_prime = True
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print(n, end=" ")
        count = count + 1
print()
print("100 以内质数共", count, "个")
