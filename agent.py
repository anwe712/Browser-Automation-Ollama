import requests
import json
from playwright.sync_api import sync_playwright

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_LIST_URL = "http://localhost:11434/api/tags"

def check_ollama():
    """Check if Ollama is running and has the required model"""
    try:
        response = requests.get(OLLAMA_LIST_URL)
        if response.status_code != 200:
            print("❌ Ollama server not responding. Make sure to run: ollama serve")
            return False

        models = response.json().get("models", [])
        model_names = [model["name"] for model in models]

        if "tinyllama:1.1b-chat-v1-q4_K_M" not in model_names:
            print("❌ tinyllama model not found. Run: ollama pull tinyllama")
            print("Available models:", model_names)
            return False

        return True
    except Exception as e:
        print(f"❌ Cannot connect to Ollama: {e}")
        print("Make sure Ollama is installed and running: ollama serve")
        return False

def get_steps(prompt):
    system_prompt = """
You are a browser automation agent.

Convert the user request into STRICT JSON.

Rules:
- ONLY return JSON (no text)
- Use this format:

[
  {"action": "open_url", "url": "..."},
  {"action": "type", "selector": "...", "text": "..."},
  {"action": "press", "key": "..."}
]

Supported actions:
- open_url
- type
- press

Examples:

User: search cats on google
[
  {"action": "open_url", "url": "https://www.google.com"},
  {"action": "type", "selector": "input[name='q']", "text": "cats"},
  {"action": "press", "key": "Enter"}
]
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "tinyllama:1.1b-chat-v1-q4_K_M",
            "prompt": system_prompt + "\nUser: " + prompt,
            "stream": False
        }
    )

    if response.status_code != 200:
        print(f"❌ Ollama API error: {response.status_code}")
        print("Response:", response.text)
        return []

    data = response.json()

    # Try different possible response keys
    text = data.get("response") or data.get("text") or data.get("content") or ""

    if not text:
        print("❌ No response content found. Available keys:", list(data.keys()))
        return []

    # Extract JSON from response (handle cases where model adds extra text)
    import re
    json_match = re.search(r'\[.*\]', text, re.DOTALL)
    if json_match:
        text = json_match.group(0)
    else:
        # Fallback: try to find JSON-like content
        start_idx = text.find('[')
        if start_idx != -1:
            text = text[start_idx:]
            # Find the matching closing bracket
            bracket_count = 0
            for i, char in enumerate(text):
                if char == '[':
                    bracket_count += 1
                elif char == ']':
                    bracket_count -= 1
                    if bracket_count == 0:
                        text = text[:i+1]
                        break

    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON from model: {e}")
        print("Raw response:", text[:500])
        return []

def run_steps(steps):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        for step in steps:
            action = step.get("action")

            if action == "open_url":
                print("🌐 Opening:", step["url"])
                page.goto(step["url"])

            elif action == "type":
                print("⌨️ Typing:", step["text"])
                page.fill(step["selector"], step["text"])

            elif action == "press":
                print("🔘 Press:", step["key"])
                page.keyboard.press(step["key"])

        input("\nPress ENTER to close browser...")
        browser.close()

# MAIN LOOP
if not check_ollama():
    print("Please fix the issues above and try again.")
    exit(1)

while True:
    user_input = input("\n💬 What do you want to do? (type 'exit' to quit): ")

    if user_input.lower() == "exit":
        break

    steps = get_steps(user_input)

    if steps:
        print("\n🧠 Plan:", steps)
        run_steps(steps)
    else:
        print("⚠️ Could not generate steps.")