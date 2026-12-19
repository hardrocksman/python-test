"""
参考答案 · 第 046 题 元音统计
难度：★☆☆ ｜ 考查点：遍历 · in

思路：思路：先把整句话 .lower() 统一成小写，判断就只写一遍。for ch in s 会逐个字符走一遍——字符串本身就能当序列遍历。
"""
s = input("输入一句话：").lower()
count = 0
for ch in s:
    if ch in "aeiou":
        count = count + 1
print("元音字母有", count, "个")
