### 1. Project

**AI Voice Assistant** – Build your own AI voice assistant using LiveKit, completely free.

---

### 2. Overview

This project demonstrates how to create an AI agent that can interact via voice—using [LiveKit’s Agents framework](https://github.com/livekit/agents). It can listen, talk, understand, see, fetch weather, search the web, and engage in natural conversation—all with open-source tools.
---

### 3. Features

* **Voice-based interaction** – Chat with the AI using your voice.
* **Vision support** – Let it "see" you or the environment using a camera (if enabled).
* **Web and weather queries** – Ask it to fetch weather, search for information, and more.
* **100% free tools** – Built entirely with free-to-use services and resources.

---

### 4. LiveKit Integration

This project leverages the official `livekit/agents` framework—designed for building real-time, multi-modal voice AI agents, with flexible integrations for speech-to-text, text-to-speech, LLMs, and more.

---

### 5. Getting Started

#### Prerequisites

* Python 3.9 – 3.12
* LiveKit Cloud account or self-hosted server
* API keys:

  * `OPENAI_API_KEY` (or alternative LLM provider)
  * Deepgram, Cartesia, ElevenLabs, or other STT/TTS provider (optional)

#### Installation

```bash
git clone <your-repo-url>
cd your-repo
python3 -m venv venv
source venv/bin/activate
pip install livekit-agents
# or:
pip install "livekit-agents[openai,deepgram,elevenlabs]" 
```



#### Configuration

Create a `.env` file and include:

```
LIVEKIT_URL=<your-livekit-url>
LIVEKIT_API_KEY=<livekit-api-key>
LIVEKIT_API_SECRET=<livekit-api-secret>
OPENAI_API_KEY=<openai-key>
# Optional: STT/TTS configuration as needed
```

---

### 6. Usage Examples

#### Run Local Agent (Console Mode)

```bash
python agent.py console
```

#### Development Mode (Hot Reload + LiveKit Client)

```bash
python agent.py dev
```

#### Production Mode

```bash
python agent.py start
```

---

### 7. Code Structure Overview

A typical layout might look like:

```
├── agent.py           # Entrypoint for creating and running your agent
├── tools.py           # Optional tools (weather lookup, web search, etc.)
├── prompts.py         # Instructions and prompt templates for the LLM
├── requirements.txt
├── README.md
└── .env
```

Consider including helper tools as function tools, similar to those shown in LiveKit examples (e.g., weather lookup) to build a richer assistant.

---

### 8. Example Usage Snippet

```python
from livekit.agents import Agent, AgentSession, function_tool
from livekit.plugins import deepgram, openai, elevenlabs

@function_tool
async def lookup_weather(context, location: str):
    # Implement your weather lookup here
    return {"weather": "sunny", "temperature": 28}

async def entrypoint(ctx):
    await ctx.connect()
    agent = Agent(
        instructions="You are a helpful AI assistant.",
        tools=[lookup_weather]
    )
    session = AgentSession(
        stt=deepgram.STT(model="nova-3"),
        llm=openai.LLM(model="gpt-4o-mini"),
        tts=elevenlabs.TTS()
    )
    await session.start(agent=agent, room=ctx.room)
    await session.generate_reply(instructions="Greet the user and ask how you may help them today.")

if __name__ == "__main__":
    import uv
    from livekit.agents import cli
    cli.run_app(entrypoint_fnc=entrypoint)
```


---

### 9. Optional: Vision Support

To enable camera vision (so the AI can "see"), follow LiveKit's Vision Quickstart:

* Use `AutoSubscribe.SUBSCRIBE_ALL` in `ctx.connect(...)`
* Capture frames with `get_latest_image()` and pass them to the LLM via callback
  ([LiveKit Docs][3])

---

### 10. Contributing

Contributions welcome! Please:

* Open issues for bugs or ideas
* Submit pull requests with improvements
* Add features, optimizations, or samples
