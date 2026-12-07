import gradio as gr
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:3b"


def generate_code(prompt: str) -> str:
    """Send a coding prompt to the local Ollama model and return the response."""
    prompt = (prompt or "").strip()
    if not prompt:
        return "Please enter a coding prompt."

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_ctx": 4096,
            "num_predict": 1024,
            "temperature": 0.2,
        },
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=300)
        response.raise_for_status()
        result = response.json()
        return result.get("response", "No response returned by the model.").strip()
    except requests.exceptions.ConnectionError:
        return (
            "Could not connect to Ollama at http://localhost:11434. "
            "Make sure Ollama is running, then try again."
        )
    except requests.exceptions.Timeout:
        return "The request timed out. Try a shorter prompt or try again."
    except Exception as e:
        return f"An error occurred: {e}"


demo = gr.Interface(
    fn=generate_code,
    inputs=gr.Textbox(
        lines=6,
        label="Coding Prompt",
        placeholder="Example: Write a Python function that checks if a number is prime.",
    ),
    outputs=gr.Textbox(lines=18, label="Assistant Response"),
    title="Local Coding Assistant",
    description=(
        "A local AI coding assistant powered by Ollama "
        f"({MODEL_NAME}). Runs entirely on your machine."
    ),
    examples=[
        ["Write a Python function that checks if a number is prime."],
        ["Write a Python function that reverses a string."],
        ["Create a Python function that returns the Fibonacci sequence up to n terms."],
    ],
)

if __name__ == "__main__":
    demo.launch()
