"""
参考答案 · 第 045 题 复利存钱罐
难度：★★☆ ｜ 考查点：while · 增长模拟

思路：答案是 15 年，到期约 20789 元。「多出来的那 789 元」说明翻倍是「超过去」，不是恰好——边界条件想清楚了吗？
"""
money = 10000
year = 0
while money < 20000:
    money = money * 1.05
    year = year + 1
print(year, "年后翻倍，此时有", round(money, 2), "元")
