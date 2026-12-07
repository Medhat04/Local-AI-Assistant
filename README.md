# Local AI Assistant

A local coding assistant built with **Gradio** and **Ollama**, running entirely on your machine.

## Model
- `qwen2.5-coder:3b` (coding model, pulled from the Ollama library)

## Setup

1. Install [Ollama](https://ollama.com/).
2. Pull the model:
   ```bash
   ollama pull qwen2.5-coder:3b
   ```
3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app/main.py
   ```
5. Open the local Gradio URL shown in the terminal (usually `http://127.0.0.1:7860`).

## Project Structure

```text
.
├── app/
│   └── main.py
├── requirements.txt
└── README.md
```

## Notes
- The app sends prompts to the local Ollama API at `http://localhost:11434/api/generate`.
- No cloud API key is required.
