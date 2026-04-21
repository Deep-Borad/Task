# Task 3: Log File Parsing

# Input Dataset (log.txt)
# INFO 2024-01-01 User login success user_id=101
# ERROR 2024-01-01 Payment failed user_id=102
# INFO 2024-01-02 User login success user_id=103
# ERROR 2024-01-02 Timeout error user_id=101
# ERROR 2024-01-03 Payment failed user_id=101

# Requirements
# Count:
# Total ERROR logs
# Errors per user


from collections import defaultdict

log_data = """INFO 2024-01-01 User login success user_id=101
ERROR 2024-01-01 Payment failed user_id=102
INFO 2024-01-02 User login success user_id=103
ERROR 2024-01-02 Timeout error user_id=101
ERROR 2024-01-03 Payment failed user_id=101"""

total_errors = 0
user_error_count = defaultdict(int)

# Parsing
for line in log_data.strip().split('\n'):
    if line.startswith('ERROR'):
        total_errors += 1
        # Extract user_id (assuming it's at the end)
        user_id = line.split('user_id=')[-1]
        user_error_count[user_id] += 1

# Output Results
print(f"Total ERROR logs: {total_errors}")
print("Errors per user:")
for user, count in user_error_count.items():
    print(f"{user}: {count}")
