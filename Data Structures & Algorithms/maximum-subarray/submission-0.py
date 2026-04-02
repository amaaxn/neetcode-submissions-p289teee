class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curmax, recmax = 0, float('-inf')
        for c in nums:
            curmax = max(c, curmax + c)
            recmax = max(recmax, curmax)
        return recmax