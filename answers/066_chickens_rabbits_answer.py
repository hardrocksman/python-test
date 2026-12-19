"""
参考答案 · 第 066 题 鸡兔同笼
难度：★☆☆ ｜ 考查点：枚举 · 一千五百年名题

思路：思路：答案是鸡 23、兔 12。枚举把「解方程」变成了「逐个试」——计算机最擅长的事，也是小学生最稳的解题路。
"""
for chicken in range(36):
    rabbit = 35 - chicken
    if chicken * 2 + rabbit * 4 == 94:
        print("鸡", chicken, "只，兔", rabbit, "只")
