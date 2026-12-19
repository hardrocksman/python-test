"""
参考答案 · 第 020 题 超市满减
难度：★☆☆ ｜ 考查点：elif · 就高原则

思路：思路：elif 的顺序就是「从高档往低档检查」，第一个成立的就用它。把顺序反过来写会怎样？320 块只减 10 元——这就是顺序的意义。
"""
price = float(input("商品总价："))
if price >= 300:
    pay = price - 50
elif price >= 200:
    pay = price - 30
elif price >= 100:
    pay = price - 10
else:
    pay = price
print("应付", pay, "元")
