from flask import Flask, render_template, request
import markdown
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    product = request.form["product"]
    description = request.form["description"]
    audience = request.form["audience"]
    tone = request.form["tone"]

    prompt = f"""
    Write a professional sales pitch.

    Product: {product}
    Description: {description}
    Target Audience: {audience}
    Tone: {tone}

    Create an attractive and persuasive sales pitch.
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()

        pitch = response.json()["response"]
        pitch = markdown.markdown(pitch)

    except requests.exceptions.Timeout:
        pitch = "AI is taking too long to respond. Please try again."

    except requests.exceptions.ConnectionError:
        pitch = "Ollama is not running. Please start Ollama and try again."

    except Exception:
        pitch = "Something went wrong. Please try again."

    return render_template(
        "result.html",
        pitch=pitch
    )


if __name__ == "__main__":
    app.run(debug=True)