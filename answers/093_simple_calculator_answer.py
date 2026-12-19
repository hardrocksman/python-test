"""
参考答案 · 第 093 题 简易计算器
难度：★★☆ ｜ 考查点：def · 分支 · 防御

思路：思路：函数返回的不一定是数字，也可以是提示文字——「程序要为坏输入做准备」是工程思维的第一课。真实程序绝不能在用户输入 0 时崩溃。
"""
def calc(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return "除数不能为 0"
        return a / b
    return "不认识的运算符"

print(calc(8, "+", 2))    # 10
print(calc(8, "/", 0))    # 除数不能为 0
print(calc(8, "^", 2))    # 不认识的运算符
