"""
参考答案 · 第 087 题 质数检查员函数版
难度：★★☆ ｜ 考查点：def · 提前 return

思路：思路：函数里「发现反例立刻 return False」比标志变量更利落——return 是函数版的 break。为什么检查到 √n 就够：若有大于 √n 的因数，必伴着一个小于 √n 的。
"""
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

for n in range(2, 51):
    if is_prime(n):
        print(n, end=" ")
print()
