"""
参考答案 · 第 071 题 数字密码锁
难度：★☆☆ ｜ 考查点：排列 · 三重枚举

思路：思路：24 个 = 4 × 3 × 2。print 的 sep="" 把三个数字连成一个数。数学课上你算过排列数，现在让程序把它们一个个「摆」出来。
"""
count = 0
for a in range(1, 5):
    for b in range(1, 5):
        for c in range(1, 5):
            if a != b and b != c and a != c:
                print(a, b, c, sep="")
                count = count + 1
print("共", count, "个")
