"""
参考答案 · 第 012 题 成绩五档
难度：★☆☆ ｜ 考查点：if / elif · 区间

思路：思路：elif 从上往下逐条检查，前面拦住的范围后面就不用再写——所以只写 s >= 80 就够了，不用写 s >= 80 and s < 90。想想为什么。
"""
s = int(input("输入分数："))
if s >= 90:
    print("等级 A")
elif s >= 80:
    print("等级 B")
elif s >= 70:
    print("等级 C")
elif s >= 60:
    print("等级 D")
else:
    print("等级 E")
