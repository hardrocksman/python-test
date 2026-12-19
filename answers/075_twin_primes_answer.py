"""
参考答案 · 第 075 题 孪生素数
难度：★★☆ ｜ 考查点：标志变量 · 相邻关系

思路：思路：8 对，最后一对是 (71, 73)。last 是「记忆变量」——循环里需要记住上一步的值时就这么做，下一关约瑟夫环还会用到这个意识。
"""
count = 0
last = -1
for n in range(2, 101):
    is_p = True
    for i in range(2, n):
        if n % i == 0:
            is_p = False
            break
    if is_p:
        if n - last == 2:
            print("(", last, ",", n, ")")
            count = count + 1
        last = n
print("共", count, "对")
