"""
参考答案 · 第 015 题 三角形守门员
难度：★☆☆ ｜ 考查点：and · 组合条件

思路：三个条件缺一不可，全部用 and 连接。试试 1、1、2——正好「之和等于」第三边也不行，必须严格大于。
"""
a = int(input("边 1："))
b = int(input("边 2："))
c = int(input("边 3："))
if a + b > c and a + c > b and b + c > a:
    print("能组成三角形")
else:
    print("不能组成三角形")
