# scenario: Data transformation
transactions = [
    {"amount": 100, "currency": "USD"},
    {"amount": 200, "currency": "EUR"},
    {"amount": 150, "currency": "USD"},
]

# Lambda for currency conversion
convert_to_usd = lambda x: x["amount"] * 1.1 if x["currency"] == "EUR" else x["amount"]

# Apply conversion
usd_values = list(map(convert_to_usd, transactions))
print("Converted amounts:", usd_values)

# Lambda for sorting
sorted_transactions = sorted(transactions, key=lambda x: x["amount"], reverse=True)
print("Sorted transactions:", sorted_transactions)
