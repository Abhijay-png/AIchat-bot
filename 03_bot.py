# It screenscrapes a chat window using pyautogui (mouse/keyboard automation).
# It copies the chat history to the clipboard.
# It tries to detect whether the last message was from "Manisha".
# If yes, it uses Google’s Gemini (gemini-1.5-flash) to generate a Hinglish “roasty” reply, pastes it back into the chat textbox, and hits Enter.
# This runs forever in an infinite loop with 5-second polling.


import re
import pyautogui
import time
import pyperclip
import google.generativeai as genai

# Configure Gemini with your Google API key
genai.configure(api_key="AIzaSyASFM0p6mOGnfyL1DLoFdIb2vgxnw_Chjg")  # API key used here

# Load the Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")





def is_last_message_from_sender(chat_log, sender_name="Raju"):
    messages = chat_log.strip().split("/2025] ")[-1]
    return sender_name in messages

# Function to clean chat (remove [time, date] and sender name)
def clean_chat(chat_text):
    # Removes patterns like: [11:27 pm, 2/9/2025] Abhijay:
    cleaned = re.sub(r"\[\d{1,2}:\d{2}\s?(?:am|pm),\s\d{1,2}/\d{1,2}/\d{4}\]\s.*?:\s", "", chat_text)
    return cleaned.strip()

# Step 1: Click on Chrome
pyautogui.click(1146, 1038)
time.sleep(1)

while True:
    time.sleep(5)

    # Step 2: Select chat
    pyautogui.moveTo(706, 290)         # Move the mouse to the starting position of the chat area
    pyautogui.dragTo(1763, 895, duration=2.0, button='left')

    # Step 3: Copy
    pyautogui.hotkey('ctrl', 'c')        # hotkey() = A function that presses two or more keys together (like a shortcut).
    time.sleep(2)
    pyautogui.click(1994, 281)

    # Step 4: Paste into Python
    chat_history = pyperclip.paste()
    print(chat_history)
    print(is_last_message_from_sender(chat_history))

    if is_last_message_from_sender(chat_history):
        # Use Gemini to generate response
        prompt = f"""
        Tum Abhijay ho – ek Indian coder jo apne doston se casual Hi55nglish me baat karta hai.
        Tumhare replies chhote, simple aur natural hone chahiye (bilkul WhatsApp style).
        Na zyada formal, na over-funny, bas normal insaan jaisa jawab:\n{chat_history}
        """

        response = model.generate_content(prompt)
        reply_text = response.text.strip()

        pyperclip.copy(reply_text)

        # Step 5: Click on text box
        pyautogui.click(818,962)
        time.sleep(1)  #waiting period

        # Step 6: Paste reply
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.5)

        # Step 7: Send
        pyautogui.press("enter")    # press() = when it’s a single key (like "enter", "tab", "a", etc.).



