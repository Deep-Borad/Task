# Task 2: CSV File Processing

# Input Dataset (transactions.csv)
# id,user_id,amount,status
# 1,101,500,completed
# 2,102,300,failed
# 3,101,200,completed
# 4,103,700,completed
# 5,104,invalid,completed
# 6,105,400,failed
# 7,101,100,completed

# Requirements
# Ignore rows where:
    # amount is invalid
# Only include status = completed
    # Output:
    # Total amount per user
    # Number of successful transactions per user

import pandas as pd

df = pd.read_csv('transactions.csv')

df = df[df['status'] == 'completed']

df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
df = df.dropna(subset=['amount'])

result = df.groupby('user_id').agg(
    total_amount=('amount', 'sum'),
    successful_transactions=('amount', 'count')
)

print(result)
