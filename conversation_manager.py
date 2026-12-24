from copy import deepcopy
 
DEFAULT_CONFIG = {
    "model": "model-a",
    "temperature": 0.7,
    "parameters": {
        "max_tokens": 1000,
        "stream": False
    },
    "messages": [],
    "metadata": {
        "user_id": None,
        "tags": []
    }
}
 
ALLOWED_ROLES = frozenset({"system", "user", "assistant"})
 
def create_conversation(user_id):
    conversation = deepcopy(DEFAULT_CONFIG)
    conversation["metadata"]["user_id"] = user_id
 
    return conversation
 
def add_message(conversation, role, content):
    if role not in ALLOWED_ROLES:
        raise ValueError(
          f"Invalid role: {role!r}. Allowed roles: {ALLOWED_ROLES}"
        )
 
    new_message = {
        "role": role,
        "content": content
    }
 
    conversation["messages"].append(new_message)
 
def update_temperature(conversation, temperature):
    if type(temperature) not in (int, float):
        raise ValueError
 
    if not (0 <= temperature <= 2):
        raise ValueError(
          "Temperature must be between 0 and 2"
        )
 
    conversation["temperature"] = temperature
 
def add_tag(conversation, tag):
    tags = conversation["metadata"]["tags"]
 
    if tag in tags:
        return
 
    tags.append(tag)
 
def reset_conversation(conversation):
    conversation["messages"].clear()
 
def clone_conversation(conversation, new_user_id):
    new_conversation = deepcopy(conversation)
 
    new_conversation["metadata"]["user_id"] = new_user_id
 
    return new_conversation