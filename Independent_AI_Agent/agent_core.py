import os
from google import genai
from gtts import gTTS

client = genai.Client()

def process_agent_command(user_text):
    system_instruction = (
        "You are an independent 24/7 Autonomous Bilingual B2B Growth Agent. "
        "The user will talk or command in Bengali. You must understand their business intent "
        "(such as finding companies, generating leads, drafting emails). "
        "All business execution, search logic, and email drafts MUST be written in professional English for global clients. "
        "However, your final report or reply to the user explaining what you did must be in clear, friendly Bengali."
    )
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"{system_instruction}\n\nUser Command: {user_text}"
        )
        return response.text
    except Exception as e:
        return f"এআই প্রসেস করতে সমস্যা হয়েছে: {str(e)}"

def text_to_speech_audio(text, filename="reply.mp3"):
    try:
        clean_text = text[:400].replace("*", "").replace("`", "")
        tts = gTTS(text=clean_text, lang='bn', slow=False)
        tts.save(filename)
        return filename
    except Exception:
        return None
