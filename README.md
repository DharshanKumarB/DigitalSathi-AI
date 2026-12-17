# DigitalSathi AI

**Multilingual AI Tutor for Essential Digital Literacy and Online Safety**

A zero-API-cost mini-project prototype built with Python, Streamlit and JSON. It supports English, Kannada and Hindi.

## Modules
1. Multilingual AI Digital Literacy Tutor
2. Digital Skills and Online Safety Learning
3. Digital Literacy Quiz and Assessment

## Technology
- Python 3.9 or later
- Streamlit
- JSON files
- Python standard library

No OpenAI API key, paid API, database server, or model download is required.

## Run locally

### 1. Extract the ZIP
Extract `DigitalSathi_AI.zip` to a folder.

### 2. Open a terminal in the project folder
```bash
cd DigitalSathi_AI
```

### 3. Create and activate a virtual environment (recommended)

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:
```powershell
py -m venv .venv
.venv\Scripts\activate
```

### 4. Install the dependency
```bash
python -m pip install -r requirements.txt
```
Internet is needed for this initial installation unless Streamlit is already installed.

### 5. Start the application
```bash
streamlit run app.py
```
The browser normally opens at `http://localhost:8501`.

## Offline use
After Python and Streamlit have been installed, the app runs locally and reads its content from JSON files. No runtime API call is made. The application does not need internet access while running locally.

## Project structure
```text
DigitalSathi_AI/
├── app.py
├── requirements.txt
├── modules/
│   ├── chatbot.py
│   ├── learning.py
│   └── quiz.py
├── data/
│   ├── knowledge_base.json
│   └── quiz_questions.json
└── utils/
    └── language.py
```

## How the chatbot works
1. User selects a language.
2. User types a question.
3. Python compares words in the question with topic keywords in the selected language's JSON knowledge base.
4. The app displays the matching prepared explanation and safety tip.
5. If no keyword matches, the app displays a helpful fallback message.

This is a rule-based educational chatbot prototype. It is not a generative large language model and does not understand every possible sentence. Add keywords and reviewed content to `data/knowledge_base.json` to expand its coverage.

## How to add content
Edit `data/knowledge_base.json`. Each language must have:
- `welcome`
- `fallback`
- `topics` (each topic has `id`, `title`, `keywords`, `summary`, `details`, `safety`)

Edit `data/quiz_questions.json` to add questions. Keep the `answer` value as a zero-based option index (first option = 0).

## Testing checklist
- Start the app with `streamlit run app.py`.
- Select each of the three languages.
- Ask a question containing a supported keyword, such as "How can I create a strong password?".
- Ask an unrelated question and verify the fallback response.
- Open each learning topic.
- Complete the quiz and verify the score and explanations.
- Change language and verify that the content and quiz change.

## Limitations
- Chatbot answers come from curated, predefined content.
- Keyword matching may not recognize misspellings, synonyms or complex questions.
- Translation quality depends on the manually prepared language content.
- This prototype does not store user accounts, chat history permanently, or quiz history.
- It is an educational awareness tool, not a replacement for official bank, government or cybersecurity advice.

## Safety note
For suspected financial cyber fraud in India, contact your bank immediately and report through https://cybercrime.gov.in/ or call 1930. Do not share OTPs, passwords, UPI PINs or card security details.
