from collections import Counter, defaultdict


api_logs = [
    {"user_id": 101, "model": "A", "tokens": 150},
    {"user_id": 102, "model": "B", "tokens": 300},
    {"user_id": 101, "model": "A", "tokens": 200},
    {"user_id": 103, "model": "A", "tokens": 100},
    {"user_id": 102, "model": "C", "tokens": 400},
    {"user_id": 101, "model": "B", "tokens": 250},
    {"user_id": 103, "model": "A", "tokens": 50}
]
api_logs_2 = [
    
]

def analyze_api_usage(logs):
    tokens_by_user = defaultdict(int)
    tokens_by_model = defaultdict(int)
    models_by_user = defaultdict(set)
    queries_by_user = defaultdict(int)

    for usage_data in logs:
        tokens_by_user[usage_data["user_id"]] += usage_data["tokens"]
        tokens_by_model[usage_data["model"]] += usage_data["tokens"]
        models_by_user[usage_data["user_id"]].add(usage_data["model"])
        queries_by_user[usage_data["user_id"]] += 1

    count_token_by_user = Counter(tokens_by_user)
    total_tokens = count_token_by_user.total()
    count_active_users = Counter(queries_by_user).most_common(1)
    if len(count_active_users) > 0:
        most_active_user = count_active_users[0][0]
    else:
        most_active_user = None
    highest_token_usage = count_token_by_user.most_common(1)
    if len(highest_token_usage) > 0:
        highest_token_usage_user = highest_token_usage[0][0]
    else:
        highest_token_usage_user =None

    return {
        "total_tokens": total_tokens,
        "tokens_by_user": dict(tokens_by_user),
        "tokens_by_model": dict(tokens_by_model),
        "models_by_user": dict(models_by_user),
        "most_active_user": most_active_user,
        "highest_token_usage_user": highest_token_usage_user
    }

#print(analyze_api_usage(api_logs))
print(analyze_api_usage(api_logs_2))
