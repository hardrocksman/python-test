"""
参考答案 · 第 043 题 跳七游戏
难度：★☆☆ ｜ 考查点：continue · 字符串判断

思路：思路：continue 是「跳过这个、继续下一个」，break 是「整个结束」——两个必须分清。想想 17（含 7 但不是 7 的倍数）和 49（7 的倍数）是否都被跳过了。
"""
for i in range(1, 101):
    if i % 7 == 0 or "7" in str(i):
        continue
    print(i, end=" ")
print()
