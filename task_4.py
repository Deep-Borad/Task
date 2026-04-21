# Task 4: Deduplication
# Input Dataset
# data = [1,2,3,2,4,5,1,6,3,7,8,5]

# Requirements
# Return:
# Unique elements (order preserved)
# Count of duplicates removed

data = [1,2,3,2,4,5,1,6,3,7,8,5]

unique_ordered = list(dict.fromkeys(data))
duplicates_count = len(data) - len(unique_ordered)

output = {
    "unique": unique_ordered,
    "duplicates_removed": duplicates_count
}
