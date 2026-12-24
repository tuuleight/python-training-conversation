required_tools = {
    "email",
    "database",
    "excel",
    "search"
}

available_tools = {
    "database",
    "search",
    "calendar",
    "pdf",
    "email"
}

{
    "has_all_permissions": False,
    "missing_tools": {"excel"},
    "unused_tools": {"calendar", "pdf"},
    "shared_tools": {"email", "database", "search"}
}

def analyze_permissions(required, available):
    has_all_permissions = required == available
    missing_tools = set(required) - set(available)
    unused_tools = set(available) - set(required)
    shared_tools = set(available) & set(required)

    return {
        "has_all_permissions": has_all_permissions,
        "missing_tools": missing_tools,
        "unused_tools": unused_tools,
        "shared_tools": shared_tools
    }

print(analyze_permissions(required_tools, available_tools))