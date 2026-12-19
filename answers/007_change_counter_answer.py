"""
参考答案 · 第 007 题 找零柜台
难度：★☆☆ ｜ 考查点：算术 · 组合

思路：思路：又是 // 和 % 的一唱一和。输入 0、99、100 三个极端值检查边界，这是好习惯。
"""
price = int(input("请输入商品价格："))
change = 100 - price
tens = change // 10
ones = change % 10
print("找零", change, "元")
print("需要", tens, "张 10 元和", ones, "个 1 元")
