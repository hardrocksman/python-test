"""
参考答案 · 第 061 题 手写 reverse
难度：★☆☆ ｜ 考查点：倒序遍历

思路：思路：range(len-1, -1, -1) 从 4 数到 0。end 是 -1 看着怪，其实是「走到 0 之后停」的意思——倒序 range 的固定搭配，值得记住。
"""
nums = [1, 2, 3, 4, 5]
rev = []
for i in range(len(nums) - 1, -1, -1):
    rev.append(nums[i])
print(rev)
