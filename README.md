# 🤖 AURA – Multimodal Agentic AI Assistant

**AURA** is a real-time **multimodal AI assistant** capable of seeing, listening, understanding, and speaking back.  
It combines **voice recognition, computer vision, large language models (Gemini), and real-time speech synthesis** to create a seamless human-AI interaction system.

AURA can **analyze the environment through a webcam, understand spoken questions, reason about them using an LLM agent, and respond naturally using speech synthesis.**

---

# 🌍 Features

### 🎤 Voice Interaction
- Continuous voice capture using **SpeechRecognition**
- Fast transcription powered by **Groq Whisper**

### 👁 Computer Vision
- Real-time webcam frame analysis using **OpenCV**
- Visual reasoning via **Gemini Vision**

### 🧠 AI Reasoning
- **LangGraph agent architecture**
- Dynamically decides when to:
  - answer normally
  - analyze the webcam
  - perform tool-based reasoning

### 🔊 Voice Output
- High-quality speech generation using **ElevenLabs**
- Audio playback handled with **pydub**

### 💬 Interactive Interface
- Built using **Gradio**
- Chat-style interface with:
  - live webcam feed
  - conversation history
  - voice interaction loop

---

# 🛠 Tech Stack

| Category | Technology |
|--------|--------|
| LLM | Google Gemini |
| Agent Framework | LangChain + LangGraph |
| Vision | OpenCV |
| Speech-to-Text | SpeechRecognition + Groq Whisper |
| Text-to-Speech | ElevenLabs API |
| Interface | Gradio |
| Utilities | dotenv, asyncio, subprocess, pydub, ffmpeg |

---

# 📂 Project Structure

```
AURA-Agentic-Assistant/
│
├── main.py               # Gradio interface + system orchestrator
├── ai_agent.py           # LangGraph agent + Gemini configuration
├── tools.py              # Vision analysis tool
├── speech_to_text.py     # Microphone capture + transcription
├── text_to_speech.py     # ElevenLabs speech generation
│
├── requirements.txt      # Python dependencies
├── .env                  # API keys
└── README.md
```


---

# ⚡ System Workflow

1️⃣ User speaks into the microphone  
2️⃣ Audio is transcribed using **Groq Whisper**  
3️⃣ The **LangGraph agent (Gemini)** processes the request  
4️⃣ If vision is required → the webcam frame is analyzed  
5️⃣ The assistant generates a response  
6️⃣ Response is converted to speech using **ElevenLabs**  
7️⃣ Output is displayed in the **Gradio chat interface**

---

# ⚙️ Installation

### 1️⃣ Clone the repository


git clone https://github.com/NeuroNaman/AURA-Agentic-Assistant

cd AURA-Agentic-Assistant


### 2️⃣ Install dependencies


pip install -r requirements.txt


### 3️⃣ Create `.env` file


GROQ_API_KEY=your-groq-api-key
ELEVENLABS_API_KEY=your-elevenlabs-key
GOOGLE_API_KEY=your-gemini-api-key


### 4️⃣ Run the application


python main.py


---

# 💡 Example Queries

Try asking AURA:

- “What do you see in the webcam?”
- “How many people are visible in the frame?”
- “Do I look tired today?”
- “Describe what is behind me.”
- “What is the capital of Italy?”

---

# 📈 Potential Applications

- AI visual companions
- Accessibility assistants for visually impaired users
- Interactive educational AI agents
- Smart home visual assistants
- Live event narration AI

---

# 🚀 Future Improvements

- Browser deployment (Streamlit / HuggingFace Spaces)
- Multi-language voice support
- Face recognition and emotion analysis
- Long-term memory for conversations
- Faster real-time streaming pipeline

---

# 👨‍💻 Author

Built with passion by **Naman Nanda**