# %%
# Create the function with transactions being the a listof strings
def calc_cap_gain(transactions):
    # initialize an empty list for the bought shares & a way to track the total gain
    bought_shares = []
    total_gain = 0
    # create a for loop to go through each transaction in the inputted list
    for transaction in transactions:
        parts = transaction.split()
        action = parts[0]
        shares = int(parts[1])
        price = int(parts[4])
        # if the action is buy, then it gets appended to the bought_shares list
        if action == "buy":
            bought_shares.append((shares, price))
        # otherwise, if the action is sell, then it will process that transaction
        elif action == "sell":
            shares_to_sell = shares
            # while theres still shares to sell, it will keep processing the transactions
            while shares_to_sell > 0:
                oldest_shares, purchase_price = bought_shares.pop(0)
                # if the oldest shares are <= the shares to be sold, then it'll calculate the gain
                if oldest_shares <= shares_to_sell:
                    gain = (price - purchase_price) * oldest_shares
                    total_gain += gain
                    shares_to_sell -= oldest_shares
                # otherwise, it'll calculate the gain for the rest of the shares to be sold
                else:
                    gain = (price - purchase_price) * shares_to_sell
                    total_gain += gain
                    bought_shares.insert(0, (oldest_shares - shares_to_sell, purchase_price))
                    shares_to_sell = 0
    # this will return the total accumulated gain
    return total_gain

# %%
transactions = [
    "buy 100 shares at 25 each",
    "buy 50 shares at 30 each",
    "sell 80 shares at 35 each",
    "buy 20 shares at 28 each",
    "sell 50 shares at 40 each"
]

print(f"The total capital gain is ${calc_cap_gain(transactions)}")


