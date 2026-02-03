# Claude Code API Proxy

This repo contains a simple Docker Compose setup that exposes an OpenAI-compatible API server (via LiteLLM) which is able to utilize the API used by Claude Code - an API which usually cannot be used outside of the official tool due to restrictions imposed by Anthropic.

This allows you to use your Claude Code subscription with third-party applications like Open Web UI.

This proxy works around the restrictions imposed by Anthropic by effectively spoofing Claude Code using a custom LiteLLM hook (seen in [claude_code_spoof.py](config/claude_code_spoof.py)). This makes all requests appear to originate from the Claude Code CLI and therefore be accepted by the API.

From a user's perspective, there is no need to understand the underlying mechanics of this spoofing - simply interact with a standard OpenAI-compatible API using a fixed API key.

## Setup

To run this proxy, you will first need to create an `.env.secrets` file with the `ANTHROPIC_CLAUDE_CODE_API_KEY` environment variable set.

To obtain this value, you can follow the appropriate instructions below.

> [!NOTE]  
> To use any of the below commands, you will need to have run Claude Code at least once and logged in.

### macOS

On macOS, the environment variable value can be found by running:

```bash
security find-generic-password -s "Claude Code" -w
```

In a single command to both get this value and create the required file, run:

```bash
echo "ANTHROPIC_CLAUDE_CODE_API_KEY=$(security find-generic-password -s "Claude Code" -w)" > .env.secrets
```

### Linux

TBC - let me know if you know the command!

### Windows

TBC - let me know if you know the command!

## Running

Once your `.env.secrets` has been created, you can run the proxy (and Open Web UI) with:

```bash
docker compose up -d
```

You can then access:

- The OpenAI-compatible API at `http://localhost:4000` - and use the API key `sk-1234567890` on all requests
- The Open Web UI at `http://localhost:3030` - this requires no auth and should be automatically set up to work with the running OpenAI-compatible API

## Configuration

As this example is using LiteLLM to provide the proxy, it is possible to configure it with other models by modifying the [config.yaml](./config/config.yaml) file ([docs here](https://docs.litellm.ai/docs/proxy/configs)).

This particular setup uses a custom hook, defined in [claude_code_spoof.py](config/claude_code_spoof.py), to modify requests to the Anthropic APInti spoof requests Claude Code. If you want to add and use new/different models provided by Anthropic, using your Claude Code subscription, you will need to ensure the requests are properly modified by this hook to spoof Claude Code.

To do this, make sure the `model_name` in the `config.yaml` has the prefix `claude-code-` - see the current [config.yaml](./config/config.yaml) for examples. The custom hook will look for requests to models with this name prefix and will appropriately modify the request.