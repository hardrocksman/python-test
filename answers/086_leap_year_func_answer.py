"""
参考答案 · 第 086 题 闰年裁判员函数版
难度：★☆☆ ｜ 考查点：def · return

思路：思路：返回 False, True, True, False, True。函数版的飞跃：判断逻辑写一次，五个年份反复用——「写一次、用多次」就是函数存在的意义。
"""
def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

for y in [1900, 2000, 2020, 2021, 2024]:
    print(y, is_leap(y))
