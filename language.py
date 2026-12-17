import json
import os

LANGUAGES = {
    "English": "English",
    "ಕನ್ನಡ (Kannada)": "Kannada",
    "हिन्दी (Hindi)": "Hindi"
}

def load_language_content(language):
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "knowledge_base.json")
    with open(data_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data[language]
