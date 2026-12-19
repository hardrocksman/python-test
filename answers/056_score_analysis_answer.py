"""
参考答案 · 第 056 题 成绩分析
难度：★★☆ ｜ 考查点：统计 · 两步计算

思路：思路：平均约 81.9，高于平均 4 人。一个常见的直觉错误：以为「一半人高于平均」——分布偏斜时不对，程序不会骗人。
"""
scores = [92, 85, 78, 90, 66, 88, 74]
avg = sum(scores) / len(scores)
count = 0
for s in scores:
    if s > avg:
        count = count + 1
print("平均分", round(avg, 1), "高于平均的有", count, "人")
