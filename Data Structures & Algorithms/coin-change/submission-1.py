class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(balance):
            if balance == 0:
                return 0
            if balance in memo:
                return memo[balance]
            
            res = 1e9
            for coin in coins:
                if balance - coin >= 0:
                    res = min(res, 1 + dfs(balance - coin))
            memo[balance] = res
            return res
        minCoins = dfs(amount)
        return -1 if minCoins >= 1e9 else minCoins