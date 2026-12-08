class Solution(object):
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total_sum = sum(nums)
        curr_sum = 0
        min_avg_diff = float('inf')
        ans = -1
        for i in range(n):
            curr_sum += nums[i]
            left_part_avg = curr_sum // (i + 1)
            right_part_avg = 0
            if i != n - 1:
                right_part_avg = (total_sum - curr_sum) // (n - i - 1)
            curr_diff = abs(left_part_avg - right_part_avg)
            if curr_diff < min_avg_diff:
                min_avg_diff = curr_diff
                ans = i
        return ans