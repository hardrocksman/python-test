"""
参考答案 · 第 094 题 温度双函数
难度：★☆☆ ｜ 考查点：def · 互逆

思路：两个函数互为「逆运算」，用一个的事实检验另一个——这种交叉验证思维比公式本身更宝贵。
"""
def c_to_f(c):
    return c * 1.8 + 32

def f_to_c(f):
    return (f - 32) / 1.8

print(c_to_f(100))
print(round(f_to_c(98.6), 1))
