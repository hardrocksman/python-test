"""
参考答案 · 第 098 题 掷骰子一万次
难度：★★☆ ｜ 考查点：随机模拟 · 频率

思路：思路：7 几乎总最多——两个骰子凑出 7 的组合有 6 种（1+6、2+5、3+4、4+3、5+2、6+1），比任何别的和多。频率会告诉数学为什么。
"""
import random
counts = {}
for i in range(10000):
    s = random.randint(1, 6) + random.randint(1, 6)
    if s in counts:
        counts[s] = counts[s] + 1
    else:
        counts[s] = 1
for s in range(2, 13):
    print("点数", s, "出现", counts.get(s, 0), "次")
