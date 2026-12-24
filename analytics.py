from collections import Counter, defaultdict
from functools import reduce


def get_unique_users(conversations: list):
    return set([x["metadata"]["user_id"] for x in conversations])

def get_messages(conversations):
    all_messages = []
    
    for conversation in conversations:
        all_messages += conversation["messages"]

    return all_messages

def count_messages_by_role(conversations):
    all_messages = get_messages(conversations)
    
    all_roles = [message["role"] for message in all_messages]
        
    result = Counter(all_roles)

    return dict(result)

def group_messages_by_user(conversations):
    user_messages = defaultdict(list)

    for conv in conversations:
        messages = conv.get("messages", [])
        messages_parsed = [msg["content"] for msg in messages if len(messages) > 0]
        user_id = conv["metadata"].get("user_id")
        if user_id is not None:
            user_messages[user_id] += messages_parsed

    return dict(user_messages)

def get_most_common_words(conversations, limit=3):
    all_messages = map(lambda msg: msg["content"], get_messages(conversations))

    messages_joined = ""

    for msg in all_messages:
        messages_joined += f"{msg} "

    words = messages_joined.lower().split()

    return Counter(words).most_common(limit) 

def count_tags(conversations):
    tags = list(map(lambda conv: conv["metadata"]["tags"], conversations))
    tags_flat = []
    
    for tag_list in tags:
        tags_flat += tag_list

    return dict(Counter(tags_flat))

def generate_report(conversations):
    return {
        "total_conversations": len(conversations),
        "unique_users": len(get_unique_users(conversations)),
        "total_messages": len(get_messages(conversations)),

        "messages_by_role": count_messages_by_role(conversations),

        "messages_by_user": {key: len(group_messages_by_user(conversations)[key]) for key in group_messages_by_user(conversations)},

        "most_common_words": get_most_common_words(conversations),

        "tags": count_tags(conversations)
    }