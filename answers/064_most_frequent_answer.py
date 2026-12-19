"""
参考答案 · 第 064 题 人气之王
难度：★★☆ ｜ 考查点：count · 打擂台

思路：思路：打擂台换了擂台标准——不比数值大小，比出现次数。答案是 3 出现 3 次。若多个数字并列最多，这个程序报谁？想想（报最先达到最高的那个）。
"""
nums = [1, 3, 2, 3, 4, 3, 5, 1]
best = nums[0]
for n in nums:
    if nums.count(n) > nums.count(best):
        best = n
print("出现最多的是", best, "共", nums.count(best), "次")
