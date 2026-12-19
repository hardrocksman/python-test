"""
参考答案 · 第 092 题 字符点名册
难度：★★☆ ｜ 考查点：字典（可选）· 统计

思路：思路：字典 = 「字符 → 次数」的对照表，if ch in d 决定「登记新客户还是老客户加一」。双列表法思想完全相同，只是用两个位置对应的列表凑出对照表。
"""
def char_count(s):
    d = {}
    for ch in s:
        if ch in d:
            d[ch] = d[ch] + 1
        else:
            d[ch] = 1
    return d

print(char_count("hetao101"))
# 双列表法（没学字典时）：
# chars = []; counts = []
# for ch in s: 若 ch 不在 chars，两个列表同时登记；在，则对应计数加一
