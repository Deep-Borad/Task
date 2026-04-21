# Task 1: Transactions Processing

# Input Dataset
# [
#  {"user_id": 1, "amount": 100},
#  {"user_id": 2, "amount": 200},
#  {"user_id": 1, "amount": 150},
#  {"user_id": 3, "amount": 300},
#  {"user_id": 2, "amount": -50},
#  {"user_id": null, "amount": 500},
#  {"user_id": 4, "amount": "invalid"}
# ]

# Requirements
    # Ignore invalid records:
        # user_id is null
        # amount is not a number
    # Allow negative amounts (refunds)
        # Calculate:
        # Total spend per user
        # Top spender (highest total)

rec = [
 {"user_id": 1, "amount": 100},
 {"user_id": 2, "amount": 200},
 {"user_id": 1, "amount": 150},
 {"user_id": 3, "amount": 300},
 {"user_id": 2, "amount": -50},
 {"user_id": None, "amount": 500},
 {"user_id": 4, "amount": "invalid"}
]

user_totals = {}
for record in rec:
    uid = record.get('user_id')
    amount = record.get('amount')

    if uid and isinstance(amount, (int, float)):
        user_totals[uid] = user_totals.get(uid, 0) + amount

print("Total Spend:", user_totals)

if user_totals:
    top_spender = max(user_totals, key=user_totals.get)
    print(f"Top Spender: {top_spender}")

    