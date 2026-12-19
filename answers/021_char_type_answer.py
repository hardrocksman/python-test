"""
参考答案 · 第 021 题 字符体检中心
难度：★☆☆ ｜ 考查点：字符串方法 · 分支

思路：思路：is 系列方法返回 True 或 False，可以直接当条件用。想想为什么顺序无所谓——一个字符不可能同时是数字和大写字母。
"""
ch = input("输入一个字符：")
if ch.isdigit():
    print("这是数字")
elif ch.isupper():
    print("这是大写字母")
elif ch.islower():
    print("这是小写字母")
else:
    print("这是其他符号")
