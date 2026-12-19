"""
参考答案 · 第 095 题 成绩管理小系统
难度：★★★ ｜ 考查点：while 菜单 · 综合

思路：思路：while True + break 撑起菜单骨架；分支里再套分支处理「空列表」的边界。这就是 035、042、053 题所有本领的组装现场。
"""
scores = []
while True:
    print("==== 菜单 ====")
    print("1 添加成绩  2 查看平均分  3 查看最高分  4 退出")
    choice = input("请选择：")
    if choice == "1":
        s = float(input("输入成绩："))
        scores.append(s)
        print("已添加，当前共", len(scores), "条")
    elif choice == "2":
        if len(scores) == 0:
            print("还没有成绩")
        else:
            print("平均分", round(sum(scores) / len(scores), 2))
    elif choice == "3":
        if len(scores) == 0:
            print("还没有成绩")
        else:
            print("最高分", max(scores))
    elif choice == "4":
        print("再见！")
        break
    else:
        print("请输入 1-4")
