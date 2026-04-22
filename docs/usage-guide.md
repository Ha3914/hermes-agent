# Hermes Agent Usage Guide

This guide provides comprehensive instructions for using Hermes Agent, including CLI commands, messaging gateway setup, and common use cases.

## Table of Contents

- [CLI Usage](#cli-usage)
  - [Basic Commands](#basic-commands)
  - [Advanced Commands](#advanced-commands)
  - [Keybindings](#keybindings)
- [Messaging Gateway](#messaging-gateway)
  - [Setup](#setup)
  - [Platforms](#platforms)
  - [Commands](#commands)
- [Configuration](#configuration)
  - [Config File](#config-file)
  - [Environment Variables](#environment-variables)
- [Common Use Cases](#common-use-cases)
  - [Development Workflow](#development-workflow)
  - [Research Assistance](#research-assistance)
  - [Automation](#automation)
- [Skills System](#skills-system)
  - [Using Skills](#using-skills)
  - [Creating Skills](#creating-skills)
- [Memory Management](#memory-management)
- [Troubleshooting](#troubleshooting)

## CLI Usage

### Basic Commands

| Command | Description | Example |
|---------|-------------|---------|
| `hermes` | Start interactive CLI | `hermes` |
| `hermes model` | Choose model provider and model | `hermes model` |
| `hermes tools` | Configure enabled tools | `hermes tools` |
| `hermes setup` | Run full setup wizard | `hermes setup` |
| `hermes doctor` | Diagnose issues | `hermes doctor` |
| `hermes update` | Update to latest version | `hermes update` |

### Advanced Commands

| Command | Description | Example |
|---------|-------------|---------|
| `hermes config set` | Set config value | `hermes config set model openrouter/nous/hermes-3-llama-3.1-70b` |
| `hermes config get` | Get config value | `hermes config get model` |
| `hermes gateway` | Manage messaging gateway | `hermes gateway start` |
| `hermes cron` | Manage scheduled tasks | `hermes cron add` |
| `hermes skills` | Manage skills | `hermes skills install` |
| `hermes acp` | Start ACP server for editor integration | `hermes acp` |

### Keybindings

| Key | Action |
|-----|--------|
| `Ctrl+C` | Interrupt current operation |
| `Ctrl+D` | Exit CLI |
| `Tab` | Autocomplete commands |
| `↑`/`↓` | Navigate command history |
| `Ctrl+L` | Clear screen |

## Messaging Gateway

### Setup

1. Run the gateway setup wizard:

```bash
hermes gateway setup
```

2. Follow the prompts to configure your desired platforms (Telegram, Discord, Slack, etc.).

3. Start the gateway:

```bash
hermes gateway start
```

### Platforms

Hermes Agent supports the following messaging platforms:

- Telegram
- Discord
- Slack
- WhatsApp
- Signal
- Email
- Matrix
- Feishu
- WeChat
- Mattermost
- SMS

### Commands

Most CLI commands are available in messaging platforms by prefixing with `/`:

| Command | Description |
|---------|-------------|
| `/new` | Start a new conversation |
| `/model [provider:model]` | Change model |
| `/personality [name]` | Set personality |
| `/retry` | Retry last turn |
| `/undo` | Undo last turn |
| `/compress` | Compress context |
| `/usage` | Check usage statistics |
| `/skills` | Browse skills |
| `/stop` | Stop current operation |

## Configuration

### Config File

The main configuration file is located at `~/.hermes/config.yaml`:

```yaml
# Example config.yaml
model: openrouter/nous/hermes-3-llama-3.1-70b
reasoning_effort: balanced
toolsets:
  - hermes-default
  - hermes-web
```

### Environment Variables

Key environment variables:

| Variable | Description | Example |
|----------|-------------|---------|
| `HERMES_MODEL` | Default model | `openrouter/nous/hermes-3-llama-3.1-70b` |
| `HERMES_API_KEY` | API key for model provider | `sk-...` |
| `HERMES_LOG_LEVEL` | Log level | `DEBUG` |
| `HERMES_HOME` | Custom home directory | `/custom/path` |

## Common Use Cases

### Development Workflow

**Example: Code Refactoring**

```bash
# Start Hermes Agent
hermes

# In the CLI, request code refactoring
> Refactor the `context_engine.py` file to improve readability and performance

# Hermes will analyze the file, suggest changes, and implement them
```

**Example: Bug Fixing**

```bash
# Start Hermes Agent with the project directory
hermes --cwd /path/to/project

# In the CLI, describe the bug
> There's a bug in the `memory_provider.py` file where memories are not being saved correctly

# Hermes will investigate, identify the issue, and fix it
```

### Research Assistance

**Example: Literature Review**

```bash
# Start Hermes Agent with web tools enabled
hermes --toolsets hermes-default,hermes-web

# In the CLI, request a literature review
> Conduct a literature review on large language model alignment techniques

# Hermes will search the web, summarize findings, and present them
```

### Automation

**Example: Scheduled Report**

```bash
# Add a daily report task
hermes cron add "Daily summary" "Generate a summary of today's activities" --schedule "0 18 * * *" --platform telegram

# Start the cron scheduler
hermes cron start
```

## Skills System

### Using Skills

**Example: Using a Web Search Skill**

```bash
# In the CLI
> /web_search What's the latest research on quantum computing?

# Hermes will use the web search skill to find information
```

### Creating Skills

**Example: Creating a Custom Skill**

1. Create a skill directory:

```bash
mkdir -p ~/.hermes/skills/my-custom-skill
```

2. Create a `skill.yaml` file:

```yaml
name: My Custom Skill
description: A custom skill for specific tasks
author: Your Name
version: 1.0.0

commands:
  - name: custom_task
    description: Perform a custom task
    parameters:
      - name: input
        type: string
        required: true
        description: Input for the custom task

implementation: skill.py
```

3. Create a `skill.py` file:

```python
def custom_task(input):
    """Perform a custom task"""
    return f"Processed input: {input}"
```

4. Use the skill:

```bash
# In the CLI
> /my-custom-skill custom_task --input "Hello World"
```

## Memory Management

**Example: Managing Memories**

```bash
# In the CLI
> /memory add "I prefer using Python for development"

# Later, Hermes will remember this preference
> What programming language do I prefer?
> You prefer using Python for development.
```

**Example: Searching Sessions**

```bash
# In the CLI
> /search How to set up a Docker container

# Hermes will search past conversations for relevant information
```

## Troubleshooting

### Common Issues

1. **Model not responding**
   - Check your internet connection
   - Verify your API key is correct
   - Run `hermes doctor` to diagnose

2. **Gateway not starting**
   - Check platform credentials
   - Verify port availability
   - Check logs with `hermes gateway logs`

3. **Skills not working**
   - Ensure skills are installed in `~/.hermes/skills/`
   - Check skill dependencies
   - Run `hermes skills validate`

### Advanced Troubleshooting

For detailed logs, run Hermes with debug logging:

```bash
HERMES_LOG_LEVEL=DEBUG hermes
```

This will provide comprehensive logs to help diagnose issues.