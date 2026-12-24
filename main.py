from conversation_manager import (
    create_conversation,
    add_message,
    add_tag
)
from analytics import (
    generate_report,
    get_unique_users,
    count_messages_by_role,
    group_messages_by_user,
    get_most_common_words,
    count_tags
)

from copy import deepcopy

conversation_1 = create_conversation(101)
conversation_2 = create_conversation(102)
conversation_3 = create_conversation(101)

add_message(
    conversation_1,
    "system",
    "You are an AI assistant"
)

add_message(
    conversation_1,
    "user",
    "Python AI automation"
)

add_message(
    conversation_1,
    "assistant",
    "Python is great for automation"
)

add_message(
    conversation_2,
    "user",
    "AI and Python"
)

add_message(
    conversation_2,
    "assistant",
    "AI is powerful"
)

add_message(
    conversation_3,
    "user",
    "Python Python AI"
)

add_tag(conversation_1, "python")
add_tag(conversation_1, "automation")

add_tag(conversation_2, "ai")
add_tag(conversation_2, "python")

add_tag(conversation_3, "ai")
add_tag(conversation_3, "python")

conversations = [
    conversation_1,
    conversation_2,
    conversation_3
]
original_data = deepcopy(conversations)

report = generate_report(conversations)

assert report["total_conversations"] == 3
assert report["unique_users"] == 2
assert report["total_messages"] == 6

assert report["messages_by_role"] == {
    "system": 1,
    "user": 3,
    "assistant": 2
}

assert report["messages_by_user"] == {
    101: 4,
    102: 2
}

assert report["most_common_words"] == [
    ("python", 4),
    ("ai", 3),
    ("automation", 1)
]

assert report["tags"] == {
    "python": 3,
    "automation": 1,
    "ai": 2
}

assert conversations == original_data

print("All tests passed!")