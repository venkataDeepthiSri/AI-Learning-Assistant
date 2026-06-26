import google.generativeai as genai

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_notes(text):
    prompt = f"""
Generate concise study notes with bullet points:
{text}
"""
    response = model.generate_content(prompt)
    return response.text
