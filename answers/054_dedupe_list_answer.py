"""
参考答案 · 第 054 题 列表去重
难度：★★☆ ｜ 考查点：not in · append

思路：思路：unique 是「见过的客人名单」，不在名单上的才请进门。n in unique 本身也是一次遍历，所以这个办法慢——学习阶段没问题，效率话题后面再说。
"""
nums = [1, 2, 2, 3, 3, 3, 4, 1]
unique = []
for n in nums:
    if n not in unique:
        unique.append(n)
print(unique)
