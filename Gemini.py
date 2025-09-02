import google.generativeai as genai

# Configure Gemini with your Google API key
genai.configure(api_key="AIzaSyASFM0p6mOGnfyL1DLoFdIb2vgxnw_Chjg")

# Load model
model = genai.GenerativeModel("gemini-1.5-flash")

# Example chat history (replace with live copied chat)
chat_history = '''
[11:21 am] Manisha: Papaji ka late hai
[11:21 am] Manisha: Haa
[11:21 am] Manisha: Gaya me baitha diya jaega to hoga
[11:25 am] Abhijay: Achaa
[11:25 am] Abhijay: Achaa thik hai fir
[11:44 am] Manisha: Haa
'''

# Prompt
prompt = f"""
Tum Abhijay ho – ek Indian coder jo apne doston se casual Hinglish me baat karta hai.
Tumhare replies chhote, simple aur natural hone chahiye (bilkul WhatsApp style).
Na zyada formal, na over-funny, bas normal insaan jaisa jawab.

Chat history:
{chat_history}

👉 Ab Raju ke last message ka ek natural reply likho (bas ek line).
"""

response = model.generate_content(prompt)
print("Abhijay:", response.text.strip())
