import google.generativeai as genai

model = genai.GenerativeModel("gemini-2.5-flash")

def summarize_text(text):
    prompt = f"Summarize the following study material:\n{text}"
    response = model.generate_content(prompt)
    return response.text
