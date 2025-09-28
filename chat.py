import subprocess

def ask_ollama(prompt, model="gemma3:1b"):
    """
    Send a prompt to an Ollama model and return the response.
    """
    result = subprocess.run(
        ["ollama", "run", model],
        input=prompt,
        capture_output=True,
        text=True
    )

    if result.stderr:
        # Print errors for debugging in terminal
        print("Ollama error:", result.stderr)

    return result.stdout.strip()
