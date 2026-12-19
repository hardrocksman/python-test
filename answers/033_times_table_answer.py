"""
参考答案 · 第 033 题 九九乘法表
难度：★★☆ ｜ 考查点：嵌套循环 · 经典

思路：思路：外层管行、内层管列，列数随行号增长所以 range(1, i+1)。print 默认换行，改成 end="\t" 就不换行；每行打完用空 print() 补换行。
"""
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}×{i}={i*j}", end="\t")
    print()
