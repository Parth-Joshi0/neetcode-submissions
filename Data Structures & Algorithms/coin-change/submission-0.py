class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        amount_to_step = [float('inf')] * (amount + 1)
        amount_to_step[0] = 0

        for step in range(amount + 1):
            for coin in coins:
                if step - coin >= 0:
                    amount_to_step[step] = min(
                        amount_to_step[step],
                        amount_to_step[step - coin] + 1
                    )

        if amount_to_step[-1] == float('inf'):
            return -1

        return amount_to_step[-1]