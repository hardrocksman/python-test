"""
参考答案 · 第 018 题 三角形体检
难度：★☆☆ ｜ 考查点：嵌套分支

思路：思路：先体检、再分类，if 里套 if 叫嵌套分支。等边必须先判——等边也满足等腰条件，顺序反了答案就错了。
"""
a = int(input("边 1："))
b = int(input("边 2："))
c = int(input("边 3："))
if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("等边三角形")
    elif a == b or b == c or a == c:
        print("等腰三角形")
    else:
        print("一般三角形")
else:
    print("不能组成三角形")
