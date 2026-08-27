def min_coins_for_change(coins, amount):
    # Initialize the DP array with infinity for all amounts except 0
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  # Base case: 0 coins are needed to make an amount of 0
    
    # Iterate through all amounts from 1 to the target amount
    for i in range(1, amount + 1):
        # Check every coin denomination available
        for coin in coins:
            if i - coin >= 0:
                # Update with the minimum coins needed
                dp[i] = min(dp[i], dp[i - coin] + 1)
                
    # If the target amount cannot be formed, return -1
    return dp[amount] if dp[amount] != float('inf') else -1

# Example Execution
coin_denominations = [1, 2, 5]
target_amount = 11
result = min_coins_for_change(coin_denominations, target_amount)

print(f"Minimum coins needed for {target_amount}: {result}")
# Output: Minimum coins needed for 11: 3 (5 + 5 + 1)
