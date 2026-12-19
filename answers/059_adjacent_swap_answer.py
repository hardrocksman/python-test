"""
参考答案 · 第 059 题 相邻交换
难度：★★☆ ｜ 考查点：切片下标 · 交换

思路：思路：range(0, len-1, 2) 只踩偶数下标，每踩一次处理一对。列表有 7 个元素时最后 1 个落单怎么办？len(nums) − 1 保证不会越界，试着算一遍。
"""
nums = [1, 2, 3, 4, 5, 6]
for i in range(0, len(nums) - 1, 2):
    nums[i], nums[i + 1] = nums[i + 1], nums[i]
print(nums)
