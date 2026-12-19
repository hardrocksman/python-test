"""
参考答案 · 第 004 题 BMI 计算器
难度：★☆☆ ｜ 考查点：input · round

思路：思路：h * h 必须加括号，否则除法先算会出错——想想 w / h * h 算出来是什么。
"""
w = float(input("请输入体重（公斤）："))
h = float(input("请输入身高（米）："))
bmi = w / (h * h)
print("你的 BMI 是", round(bmi, 1))
