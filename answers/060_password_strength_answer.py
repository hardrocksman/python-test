"""
参考答案 · 第 060 题 密码强度检测器
难度：★★☆ ｜ 考查点：多条件统计

思路：思路：三个「有没有」的标志变量 + 一趟遍历，然后分支下结论。把规则先写成自己的话再动笔，这题是第五关真值推理的热身。
"""
pwd = input("设置密码：")
has_num = False
has_upper = False
has_lower = False
for ch in pwd:
    if ch.isdigit():
        has_num = True
    elif ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
if len(pwd) < 8 or (not has_num) or (not (has_upper or has_lower)):
    print("弱")
elif has_upper and has_lower and has_num:
    print("强")
else:
    print("中")
