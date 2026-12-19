"""
参考答案 · 第 090 题 两种斐波那契
难度：★★☆ ｜ 考查点：递归 vs 循环

思路：思路：递归版慢得肉眼可见——它把 fib_r(28) 算了两遍、fib_r(27) 算了三遍……重复劳动随规模指数增长；循环版每项只算一次。这是算法效率的第一堂体验课。
"""
def fib_r(n):
    if n == 1 or n == 2:
        return 1
    return fib_r(n - 1) + fib_r(n - 2)

def fib_l(n):
    a, b = 1, 1
    for i in range(n - 2):
        a, b = b, a + b
    return b

print(fib_r(30))
print(fib_l(30))
