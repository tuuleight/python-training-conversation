from collections import Counter


transaction_ids = [
    104, 101, 102, 104, 103,
    102, 105, 101, 106, 104
]

unique_transaction_ids = list(dict.fromkeys(transaction_ids))
group_ids = Counter(transaction_ids)
duplicate_ids = [k for k in group_ids.keys() if group_ids[k] > 1]

print(unique_transaction_ids)
print(dict(group_ids))
print(duplicate_ids)
print(group_ids.most_common(1)[0][0])
