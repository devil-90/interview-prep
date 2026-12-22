class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        dp = [-1]*(target+1)
        def solve(target):
            if target==0:
                return 1
            if target<0:
                return 0
            if dp[target] != -1:
                return dp[target]
            ways=0
            for num in nums:
                ways+=solve(target-num)
                dp[target] = ways
            return dp[target]
        return solve(target)
        