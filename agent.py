from tools import get_system_info, check_disk_space

def run_agent(user_request):
    """Simple rule-based agent that selects an approved system-information tool."""
    request_text = user_request.lower()

    if any(word in request_text for word in ("system", "server", "hostname", "operating system")):
        tool_used = "get_system_info"
        result = get_system_info()
    elif any(word in request_text for word in ("disk", "storage", "space")):
        tool_used = "check_disk_space"
        result = check_disk_space()
    else:
        tool_used = "no_tool"
        result = {
            "message": "I can help with system information or disk/storage usage. "
                       "Try: 'show system information' or 'check disk space'."
        }

    return {
        "user_request": user_request,
        "tool_used": tool_used,
        "result": result
    }
