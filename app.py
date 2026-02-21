from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():
    try:
        data = request.get_json(force=True)

        text = data.get("text", "").strip()
        source = data.get("source_lang", "auto")
        target = data.get("target_lang", "hi")

        if not text:
            return jsonify({"error": "Please enter text"}), 400

        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        return jsonify({"translated_text": translated})

    except Exception as e:
        print("SERVER ERROR:", e)
        return jsonify({"error": "Translation failed"}), 500


if __name__ == "__main__":
    app.run(debug=True)
