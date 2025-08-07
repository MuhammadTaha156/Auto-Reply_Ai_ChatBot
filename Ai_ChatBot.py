import pyautogui # using this to control the mouse and keyboard
import time      # using to add delays (like wait 3 seconds) / check sentence must be selected
import pyperclip  # use to copy/paste text from/to clipboard / copy chat ,generte respones and then reply the text
import requests   # use to send/receive data from the AI API / call the ai model
import re         # To work with text patterns (like picking one sentence)

# Using Api Keys Here
OPENROUTER_API_KEY = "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" #donot use my api-key
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
DEEPSEEK_MODEL = "deepseek/deepseek-chat"

#here We are add our codinates
ICON_CLICK_POSITION = (4139, 1550)
TEXT_SELECT_START = (3789, 285)
TEXT_SELECT_END = (5340, 1377)
INPUT_BOX_CLICK_POSITION = (4086,1440)  # ← Update this to match your chat input field


# Converting chat into proper message format
def parse_chat(text):
    lines = text.strip().split('\n')
    messages = [{
        "role": "system",
        "content": (
            "You are a young, casual friend talking in informal Urdu/Hinglish. use rough language"
            "Reply to the user's last message in the chat. "
            "Be short, natural, friendly and realistic, like normal WhatsApp conversation."
        )
    }]

    for line in lines:
        if ":" in line:
            parts = line.split(":", 1)
            speaker = parts[0].lower()
            message = parts[1].strip()

            if any(name in speaker for name in ["you", "taha", "user"]):
                messages.append({"role": "user", "content": message})
            else:
                messages.append({"role": "assistant", "content": message})
        else:
            messages.append({"role": "user", "content": line.strip()})

    return messages


# Extract short human-style reply
def extract_human_reply(text):
    clean = text.strip().replace('\n', ' ')
    match = re.search(r'(.+?[?.!])', clean)
    return match.group(1).strip() if match else clean


# Ask DeepSeek AI /  Send chat to AI and get reply
def ask_deepseek(conversation_text):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://localhost",
        "X-Title": "PyAutoGUI-DeepSeek",
    }

    data = {
        "model": DEEPSEEK_MODEL,
        "messages": parse_chat(conversation_text),
        "temperature": 0.7,
    }

    try:
        response = requests.post(OPENROUTER_API_URL, headers=headers, json=data)
        response.raise_for_status()
        full_reply = response.json()["choices"][0]["message"]["content"]
        return extract_human_reply(full_reply)
    except Exception as e:
        return f"API Error: {str(e)}"


# Main Program Starts
if __name__ == "__main__":
    pyautogui.FAILSAFE = True

    print("⏳ Starting in 3 seconds... Move mouse to top-left to abort.")
    time.sleep(3)

    # Click app icon
    pyautogui.click(*ICON_CLICK_POSITION)
    time.sleep(1)

    # Select conversation
    pyautogui.moveTo(*TEXT_SELECT_START)
    pyautogui.dragTo(*TEXT_SELECT_END, duration=1, button='left')
    time.sleep(0.5)

    # Copy selected text
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5)

    selected_text = pyperclip.paste()
    print(f"\n Selected Text:\n{selected_text}")

    # Get AI reply
    print("\n Asking DeepSeek AI...")
    reply = ask_deepseek(selected_text)

    # Copy and print reply
    pyperclip.copy(reply)
    print("\n✅ Final Reply:")
    print(reply)

    # Paste into input box
    print("\n Pasting into chat box...")
    pyautogui.click(*INPUT_BOX_CLICK_POSITION)
    time.sleep(0.5)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.3)
    pyautogui.press('enter')
    print(" Sent!")
