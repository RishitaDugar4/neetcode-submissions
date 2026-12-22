class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1] * (n+1)

        def dfs(n, dp):
            if n < 0:
                return 0
            if dp[n] != -1:
                return dp[n]

            dp[n] = cost[n] + min(dfs(n-1,dp), dfs(n-2,dp))
            return dp[n]

        return min(dfs(n-1, dp), dfs(n-2,dp))