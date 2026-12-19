"""
参考答案 · 第 062 题 二维数字方阵
难度：★★☆ ｜ 考查点：嵌套遍历

思路：思路：for row in grid 里 row 是一行（一个小列表），再 for n in row。row_sum 每行开头清零——又是「归位」意识。
"""
grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
total = 0
for row in grid:
    row_sum = 0
    for n in row:
        total = total + n
        row_sum = row_sum + n
    print("这一行的和是", row_sum)
print("总共有", total)
