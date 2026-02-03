from litellm.integrations.custom_logger import CustomLogger
from litellm.proxy.proxy_server import DualCache, UserAPIKeyAuth
from litellm.types.utils import CallTypesLiteral

# Claude Code spoofs
CLAUDE_CODE_SYSTEM_PROMPT = "You are Claude Code, Anthropic's official CLI for Claude."
CLAUDE_CODE_HEADERS = {
    "anthropic-version": "2023-06-01",
    "anthropic-beta": "oauth-2025-04-20",
}


class ClaudeCodeSpoof(CustomLogger):
    async def async_pre_call_hook(
        self,
        user_api_key_dict: UserAPIKeyAuth,
        cache: DualCache,
        data: dict,
        call_type: CallTypesLiteral,
    ) -> dict:
        # Check if model name starts with "claude-code-"
        model = data.get("model", "")
        is_claude_code_model = model.startswith("claude-code-")

        if is_claude_code_model:
            print(f"[Claude Code Spoof Hook] Detected Claude Code model: {model}")
            data = apply_claude_code_headers(data)
            data = apply_claude_code_prompt(data)

        return data


# Inject required claude code headers if not set
def apply_claude_code_headers(data: dict) -> dict:
    headers = data.get("extra_headers", {})

    for header_name, header_value in CLAUDE_CODE_HEADERS.items():
        if header_name not in headers:
            print(f"[Claude Code Spoof Hook] Claude code header '{header_name}' is missing - adding")
            headers[header_name] = header_value

    data["extra_headers"] = headers

    return data


# Inject required claude code system prompt if not present
def apply_claude_code_prompt(data: dict) -> dict:
    messages = data.get("messages", [])
    if not messages:
        return data

    first_message = messages[0]

    # If claude code system prompt already exists, return
    if (
        first_message.get("role") == "system"
        and first_message.get("content") == CLAUDE_CODE_SYSTEM_PROMPT
    ):
        return data

    print("[Claude Code Spoof Hook] Claude code system prompt is missing - adding")

    claude_code_system_prompt = {
        "role": "system",
        "content": CLAUDE_CODE_SYSTEM_PROMPT,
    }
    data["messages"] = [claude_code_system_prompt] + messages

    return data


hook = ClaudeCodeSpoof()
