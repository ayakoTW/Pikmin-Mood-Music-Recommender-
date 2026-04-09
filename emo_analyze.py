''' case of LLM APIs like OpenAI
from openai import OpenAI

client = OpenAI()

def analyze_emotion(user_input):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an emotion classifier. Only return one word emotion like happy, sad, angry, calm, stressed."
            },
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    emotion = response.choices[0].message.content.strip().lower()
    return emotion
'''

def analyze_emotion(user_input):
    text = user_input.lower()

    if any(word in text for word in ["tired", "exhausted", "sad", "down"]):
        return "sad"
    elif any(word in text for word in ["happy", "excited", "great"]):
        return "happy"
    elif any(word in text for word in ["angry", "annoyed"]):
        return "angry"
    elif any(word in text for word in ["calm", "peaceful", "relaxed"]):
        return "calm"
    elif any(word in text for word in ["stress", "anxious", "worried"]):
        return "stressed"
    else:
        return "neutral"