# Task 5: Streaming Data Processing
# Input Dataset
# transactions = [
#    {"user_id": 1, "amount": 100},
#    {"user_id": 2, "amount": 200},
#    {"user_id": 1, "amount": 300},
#    {"user_id": 3, "amount": 400},
#    {"user_id": 2, "amount": 100},
#    {"user_id": 1, "amount": 50}
# ]

# Requirements
# Process data as a stream (generator)
# Compute:
# Running total per user
# Yield top user at each step

def process_transaction_stream(transactions):
    user_totals = {}
    top_user = None
    max_amount = 0
    step = 0

    for tx in transactions:
        step += 1
        u_id = tx["user_id"]
        amount = tx["amount"]
        
        user_totals[u_id] = user_totals.get(u_id, 0) + amount
        
        if user_totals[u_id] > max_amount:
            max_amount = user_totals[u_id]
            top_user = u_id
        
        yield {"step": step, "top_user": top_user}

transactions = [
    {"user_id": 1, "amount": 100},
    {"user_id": 2, "amount": 200},
    {"user_id": 1, "amount": 300},
    {"user_id": 3, "amount": 400},
    {"user_id": 2, "amount": 100},
    {"user_id": 1, "amount": 50}
]

results = []
for output in process_transaction_stream(transactions):
    results.append(output)
    print(output)
