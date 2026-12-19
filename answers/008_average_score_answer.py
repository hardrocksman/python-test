"""
参考答案 · 第 008 题 平均分
难度：★☆☆ ｜ 考查点：input · 运算顺序

思路：思路：(a + b + c) 的括号不能省——不加括号除法只对 c 生效。round(值, 2) 表示保留两位小数。
"""
a = float(input("语文："))
b = float(input("数学："))
c = float(input("英语："))
avg = (a + b + c) / 3
print("平均分：", round(avg, 2))
