# 🤖 LangChain Tavily ReAct Bot

A simple AI-powered agent built using **LangChain**, **Google Gemini**, and **Tavily Search**. It uses the **ReAct (Reasoning and Acting)** agent pattern to answer user queries by searching the web and fetching weather information through custom tools.

The agent logic lives in a single module (`agent.py`) that is shared by both the Streamlit UI and the terminal interface, so there is no duplicated code.

---

## ✨ Features

- 🧠 Uses LangChain's ReAct agent for tool-based query handling.
- 🔍 Searches the web using the Tavily Search API.
- 🌤️ Fetches weather information using the WeatherStack API.
- 🤖 Integrates Google Gemini for intelligent AI-powered responses.
- 💬 Provides a simple and interactive chat interface using Streamlit.
- 💻 Supports both Streamlit UI and terminal-based execution.
- ♻️ Shared agent module: one implementation, reused by both interfaces.

---

## 🛠️ Tech Stack

| Technology | Description |
|------------|-------------|
| 🐍 Language | Python 3.11 |
| 🧠 LLM | Google Gemini |
| 🔗 Framework | LangChain |
| 🔍 Search | Tavily Search API |
| 🌦️ Weather | WeatherStack API |
| 🎨 Frontend | Streamlit |

---

## 🏗️ Architecture

```text
        ┌──────────────┐      ┌──────────────┐
        │   app.py     │      │   main.py    │
        │ (Streamlit)  │      │  (Terminal)  │
        └──────┬───────┘      └──────┬───────┘
               │                     │
               └──────────┬──────────┘
                          ▼
                  ┌───────────────┐
                  │   agent.py    │
                  │ ReAct agent + │
                  │ tools + LLM   │
                  └───────┬───────┘
                          │
            ┌─────────────┼─────────────┐
            ▼             ▼             ▼
        Gemini API    Tavily API   WeatherStack API
```

`agent.py` defines the LLM, the tools (Tavily search and weather), and the ReAct agent. Both `app.py` and `main.py` simply import and call it.

---

## 🚀 Project Setup

### 1. Clone the Repository

```bash
git clone https://github.com/irfankpm/langchain-tavily-react-bot.git
cd langchain-tavily-react-bot
```

### 2. Create a Virtual Environment

Create and activate a virtual environment:

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys 🔑

Create a `.env` file using the provided `.env.example` template.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Open the `.env` file and add your actual API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
WEATHERSTACK_API_KEY=your_weatherstack_api_key
```

> **Note:** Replace the placeholder values with your actual API keys. Never commit your `.env` file or expose your API keys publicly.

---

## ▶️ Run the Application

### 🌐 Streamlit Interface

Start the Streamlit application:

```bash
streamlit run app.py
```

Open your browser and navigate to:

```text
http://localhost:8501
```

### 💻 Run from the Terminal

Alternatively, run the application directly from the terminal:

```bash
python main.py
```

---

## 📂 Project Structure

```text
langchain-tavily-react-bot/
│
├── agent.py            # Shared ReAct agent (LLM, tools, agent setup)
├── app.py              # Streamlit UI (calls agent.py)
├── main.py             # Terminal interface (calls agent.py)
├── requirements.txt    # Project dependencies
├── .env.example        # Example environment variables
├── .env                # Actual API keys (not committed)
├── .gitignore          # Git ignored files
└── README.md           # Project documentation
```

---

## 🔐 Environment Variables

| Variable | Description |
|----------|-------------|
| `GEMINI_API_KEY` | Google Gemini API key |
| `TAVILY_API_KEY` | Tavily Search API key |
| `WEATHERSTACK_API_KEY` | WeatherStack API key |

---