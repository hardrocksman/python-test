"""
参考答案 · 第 070 题 凑硬币
难度：★★☆ ｜ 考查点：三重枚举 · 计数

思路：思路：9 种凑法。三重循环把 2 × 4 × 21 = 168 种组合全试一遍——「组合爆炸」时枚举还能撑多久？这是理解算法效率的起点。
"""
count = 0
for ten in range(0, 3):
    for five in range(0, 5):
        for one in range(0, 21):
            if ten * 10 + five * 5 + one == 20:
                print("10 元", ten, "枚 + 5 元", five, "枚 + 1 元", one, "枚")
                count = count + 1
print("共", count, "种凑法")
