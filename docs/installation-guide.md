# Hermes Agent Installation Guide

This guide provides comprehensive instructions for installing Hermes Agent on various platforms.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Quick Install](#quick-install)
- [Manual Installation](#manual-installation)
- [Platform-Specific Instructions](#platform-specific-instructions)
  - [Linux](#linux)
  - [macOS](#macos)
  - [WSL2 (Windows Subsystem for Linux)](#wsl2-windows-subsystem-for-linux)
  - [Android (Termux)](#android-termux)
- [Docker Installation](#docker-installation)
- [Verification](#verification)
- [Troubleshooting](#troubleshooting)

## Prerequisites

- Python 3.11 or later
- Git
- pip (Python package installer)
- For voice features: FFmpeg

## Quick Install

The quickest way to install Hermes Agent is using the official installation script:

```bash
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
```

This script handles platform-specific setup and installs all dependencies.

### Post-Installation Steps

After installation, reload your shell configuration:

```bash
source ~/.bashrc    # For bash users
source ~/.zshrc     # For zsh users
```

Then start Hermes Agent:

```bash
hermes
```

## Manual Installation

If you prefer to install manually, follow these steps:

### 1. Clone the Repository

```bash
git clone https://github.com/NousResearch/hermes-agent.git
cd hermes-agent
```

### 2. Create a Virtual Environment

```bash
# Using venv
python3 -m venv venv
source venv/bin/activate

# Or using uv (recommended for faster installs)
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv venv --python 3.11
source venv/bin/activate
```

### 3. Install Dependencies

```bash
# Install with all extras
uv pip install -e ".[all]"

# Or install specific extras
uv pip install -e ".[core,acp,messaging,voice]"
```

### 4. Add to PATH

Add the Hermes Agent directory to your PATH environment variable:

```bash
echo "export PATH=\"$(pwd):$PATH\"" >> ~/.bashrc
source ~/.bashrc
```

## Platform-Specific Instructions

### Linux

#### Ubuntu/Debian

```bash
# Install dependencies
sudo apt update
sudo apt install -y python3.11 python3.11-venv git ffmpeg

# Follow quick install or manual installation steps
```

#### Fedora/RHEL

```bash
# Install dependencies
sudo dnf install -y python3.11 python3.11-venv git ffmpeg

# Follow quick install or manual installation steps
```

### macOS

```bash
# Install dependencies (using Homebrew)
brew install python@3.11 git ffmpeg

# Follow quick install or manual installation steps
```

### WSL2 (Windows Subsystem for Linux)

1. Install WSL2 following the [official Microsoft guide](https://learn.microsoft.com/en-us/windows/wsl/install)
2. Open WSL2 terminal
3. Follow the Linux installation instructions above

### Android (Termux)

1. Install [Termux](https://f-droid.org/en/packages/com.termux/) from F-Droid
2. Open Termux and run:

```bash
# Update packages
pkg update && pkg upgrade -y

# Install dependencies
pkg install -y python3 git ffmpeg

# Install Hermes Agent
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash

# Start Hermes Agent
hermes
```

## Docker Installation

### Using Docker Compose

1. Create a `docker-compose.yml` file:

```yaml
version: '3.8'

services:
  hermes-agent:
    image: nousresearch/hermes-agent:latest
    volumes:
      - ~/.hermes:/root/.hermes
    environment:
      - HERMES_MODEL=openrouter/nous/hermes-3-llama-3.1-70b
    tty: true
    stdin_open: true
```

2. Start the container:

```bash
docker-compose up -d
docker exec -it hermes-agent-hermes-agent-1 hermes
```

### Building from Source

```bash
# Build the image
docker build -t hermes-agent .

# Run the container
docker run -it --volume ~/.hermes:/root/.hermes hermes-agent
```

## Verification

To verify that Hermes Agent is installed correctly, run:

```bash
hermes --version
hermes doctor
```

The `hermes doctor` command will check your configuration and report any issues.

## Troubleshooting

### Common Issues

1. **Command not found: hermes**
   - Ensure the Hermes Agent directory is in your PATH
   - Restart your terminal after installation

2. **Python version error**
   - Ensure you're using Python 3.11 or later
   - Check your Python version with `python --version`

3. **Dependency installation failed**
   - Try using `uv` instead of `pip` for faster and more reliable installs
   - Check your internet connection

4. **Permission denied**
   - Run commands with `sudo` if necessary
   - Ensure you have write permissions to the installation directory

### Advanced Troubleshooting

For more detailed troubleshooting, run:

```bash
HERMES_LOG_LEVEL=DEBUG hermes doctor
```

This will provide detailed logs to help diagnose issues.

## Next Steps

After installation, you can:

- Run `hermes setup` to configure your model provider
- Run `hermes` to start the CLI
- Run `hermes gateway` to start the messaging gateway

For more information, see the [Usage Guide](usage-guide.md).