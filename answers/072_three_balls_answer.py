"""
参考答案 · 第 072 题 三色球
难度：★★☆ ｜ 考查点：三重枚举 · 条件

思路：思路：13 种。注意「至少 1 个」直接写进了 range 的起点——把约束写进枚举范围比写进 if 更聪明，黑球可以是 0 个所以从 0 起。
"""
count = 0
for r in range(1, 6):
    for w in range(1, 5):
        for b in range(0, 4):
            if r + w + b == 8:
                print("红", r, "白", w, "黑", b)
                count = count + 1
print("共", count, "种取法")
