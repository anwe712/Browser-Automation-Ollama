# AI Browser Automation Agent

An intelligent browser automation agent that uses local AI (Ollama + TinyLlama) to interpret natural language commands and execute them as browser actions using Playwright.

## Features

- **Natural Language Processing**: Convert plain English commands into browser automation steps
- **Local AI**: Uses Ollama with TinyLlama model for privacy and offline operation
- **Browser Automation**: Powered by Playwright for reliable cross-browser automation
- **Interactive Mode**: Command-line interface for real-time browser control

## Prerequisites

- **Python 3.7+**
- **Ollama**: Local LLM server ([Install Ollama](https://ollama.ai/))
- **TinyLlama Model**: `tinyllama:1.1b-chat-v1-q4_K_M`
- **Playwright**: Browser automation framework

## Installation

1. **Install Ollama** (if not already installed):

   ```bash
   # Follow instructions at https://ollama.ai/
   ```
2. **Pull the TinyLlama model**:

   ```bash
   ollama pull tinyllama:1.1b-chat-v1-q4_K_M
   ```
3. **Start Ollama server**:

   ```bash
   ollama serve
   ```
4. **Install Python dependencies**:

   ```bash
   pip install requests playwright
   ```
5. **Install Playwright browsers**:

   ```bash
   playwright install
   ```

## Usage

1. **Start the agent**:

   ```bash
   python agent.py
   ```
2. **Enter commands in natural language**:

   ```
   💬 What do you want to do? (type 'exit' to quit): search cats on google
   ```
3. **The agent will**:

   - Convert your command to automation steps
   - Open a browser and execute the steps
   - Show you the plan before execution

## Supported Actions

The agent can perform these browser actions:

- **open_url**: Navigate to a webpage
- **type**: Enter text into form fields
- **press**: Press keyboard keys (Enter, Tab, etc.)

## Examples

- `search cats on google`
- `open youtube and search for python tutorials`
- `go to github.com and search for browser automation`

## How It Works

1. **Input Processing**: User enters a natural language command
2. **AI Interpretation**: Ollama + TinyLlama converts the command into structured JSON steps
3. **Browser Automation**: Playwright executes the steps in a Chromium browser
4. **Interactive Control**: User can observe and control the automation process

## Architecture

```
User Input → Ollama API → JSON Steps → Playwright → Browser Actions
```

## Troubleshooting

- **Ollama not responding**: Make sure `ollama serve` is running
- **Model not found**: Run `ollama pull tinyllama:1.1b-chat-v1-q4_K_M`
- **Browser issues**: Run `playwright install` to install browser binaries
- **Import errors**: Install missing Python packages with `pip install requests playwright`

## License

This project is open source. Feel free to modify and distribute.
