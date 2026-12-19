"""
参考答案 · 第 100 题 毕业作品：成绩单生成器
难度：★★★ ｜ 考查点：综合 · 分函数组织

思路：思路：五个函数?三个函数各司其职——读入（while + input）、排序（055 的冒泡搬过来，比较的是 scores[j][1]）、报告（遍历 + 累计 + 条件筛选）。这就是「自顶向下」：先想清楚分几步，再一步步实现。恭喜通关。
"""
def read_scores():
    scores = []
    while True:
        line = input("输入姓名 分数（直接回车结束）：")
        if line == "":
            break
        name, score = line.split()
        scores.append([name, float(score)])
    return scores

def sort_scores(scores):
    for i in range(len(scores) - 1):
        for j in range(len(scores) - 1 - i):
            if scores[j][1] < scores[j + 1][1]:
                scores[j], scores[j + 1] = scores[j + 1], scores[j]
    return scores

def report(scores):
    print("===== 成绩单 =====")
    rank = 1
    total = 0
    for name, score in scores:
        print("第", rank, "名", name, score, "分")
        rank = rank + 1
        total = total + score
    print("平均分", round(total / len(scores), 2))
    print("不及格名单：")
    for name, score in scores:
        if score < 60:
            print("  ", name, score)

scores = sort_scores(read_scores())
report(scores)
