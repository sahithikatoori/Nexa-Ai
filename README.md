# NexaAI — The Smarter Alexa 🤖

A voice + chat AI assistant powered by Claude LLM that solves Alexa's biggest weakness: **actual reasoning**.

## The Problem It Solves
Alexa uses rigid command patterns — it can't reason, compare, or hold context. NexaAI uses a real LLM brain to handle complex questions, product comparisons, web search, and home automation naturally.

## Features
- 💬 **Chat interface** — type any question and get reasoned answers
- 🎙️ **Voice input** — speak your question using the browser mic
- 🔊 **Voice output** — responses are read aloud automatically
- ⚖️ **Product comparison** — "Compare iPhone 16 vs Samsung S25"
- 🔍 **Web search** — real-time answers via SerpAPI (or LLM fallback)
- 🏠 **Home automation** — natural language device commands
- 🧠 **Multi-turn memory** — remembers context across the conversation

## Tech Stack
| Layer | Tool |
|---|---|
| Backend | Python + FastAPI |
| LLM | Claude API (Anthropic) |
| Voice Input | Web Speech API |
| Voice Output | Browser SpeechSynthesis |
| Web Search | SerpAPI (optional) |
| Frontend | HTML + Vanilla JS |

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/nexaai.git
cd nexaai
```

### 2. Install dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 3. Add your API keys
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### 4. Run the server
```bash
uvicorn main:app --reload --port 8000
```

### 5. Open the app
Open `frontend/index.html` in your browser, or visit `http://localhost:8000`

## Project Structure
```
nexaai/
├── backend/
│   ├── main.py          ← FastAPI server + routing
│   ├── llm.py           ← Claude API + conversation memory
│   ├── actions.py       ← web search + product comparison
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   └── index.html       ← chat + voice UI
└── README.md
```

## Why This Beats Alexa
| Feature | Alexa | NexaAI |
|---|---|---|
| Complex Q&A | ❌ | ✅ |
| Product comparison | ❌ | ✅ |
| Multi-turn memory | ❌ | ✅ |
| Real reasoning | ❌ | ✅ |
| Voice + Chat | Partial | ✅ |
| Open source | ❌ | ✅ |

## Built to solve a real problem
Amazon's Alexa has fallen significantly behind modern LLMs. This project demonstrates what a voice assistant looks like when you give it an actual reasoning engine.
