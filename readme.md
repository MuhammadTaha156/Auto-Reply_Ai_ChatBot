
# 🐦‍🔥 Auto Reply AI Chatbot using Python, OpenRouter & PyAutoGUI

This project is an **AI-powered auto-reply chatbot** built in Python. 
It automatically reads conversations from your screen (like WhatsApp or Messenger), sends the last user message to an AI model, gets a casual, human-style reply in Urdu/English, and pastes the response back into the chat input — just like a real person chatting!

---

## 💀 Features

- 🔍 Reads selected conversation directly from the screen
- 🤖 Uses **OpenRouter + DeepSeek** AI to generate intelligent replies
- 💬 Replies in **casual Urdu/English** like a friend
- 🖱️ Automatically pastes reply into your chat input box
- ⏱️ Sends the message instantly using `Enter` key

---

## 📸 Demo (GIF/Screenshot)

> ![*(Respones SS)*](<Screenshot 2025-08-07 114321.png>)

---

## 💻 Technologies Used

- **Python**
- `pyautogui` – for mouse & keyboard automation
- `pyperclip` – for clipboard access
- `requests` – for API calls
- `re` – for basic text cleanup
- **OpenRouter API** – to access DeepSeek AI chat model

---

## 🛠 How It Works

1. Selects a chat window using screen coordinates.
2. Copies the latest conversation.
3. Sends it to the AI via OpenRouter.
4. Receives a natural, friendly reply.
5. Pasts it directly into the input box and sends the message.

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/MuhammadTaha156/Auto-Reply_Ai_ChatBot.git
cd Auto Reply_Ai_ChatBot
````

### 2. Install Required Packages

```bash
pip install pyautogui pyperclip requests
```

### 3. Set Your OpenRouter API Key

Open the Python file and replace the placeholder:

```python
OPENROUTER_API_KEY = "sk-xxxxxxxxxxxxxxxx"
```

> 🔐 Keep your API key secret!

### 4. Adjust Screen Coordinates

Change these variables according to your screen:

```python
ICON_CLICK_POSITION = (...)
TEXT_SELECT_START = (...)
TEXT_SELECT_END = (...)
INPUT_BOX_CLICK_POSITION = (...)
```

Use `pyautogui.position()` to get your cursor coordinates.

---

## ✅ Example Chat Output

> **User:** Udar internship ka kiya seen hy?

> **You (AI):** Haan yar, IT services mein usually software development, networking, cybersecurity waghera ka kaam hota hai. Tumhara interest kis cheez mein hai?

---

## 🧩 Project Structure

```
├── auto_reply_ai_chatbot.py   # Main Python script
├── main.py                    # Cusor Adjustment
├── README.md                  # Project documentation
```



## 🧑‍💻 Author

**Muhammad Taha**

📍 AI Student | University of Haripur

🌐 GitHub: [@MuhammadTaha156](https://github.com/MuhammadTaha156)

🔗 Linkedin: [@Muhammad Taha](https://www.linkedin.com/in/muhammad-taha101/)

---

## 📄 License

This project is open-source under the [MIT License](LICENSE).

