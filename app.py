from flask import Flask, render_template, request, redirect
import urllib.parse

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        keyword = request.form["keyword"]
        site = request.form["site"]

        encoded = urllib.parse.quote(keyword)

        urls = {
            "google": f"https://www.google.com/search?q={encoded}",
            "chatgpt": f"https://chatgpt.com/?q={encoded}",
            "gemini": f"https://gemini.google.com/",
            "claude": f"https://claude.ai/",
            "perplexity": f"https://www.perplexity.ai/search?q={encoded}",
            "youtube": f"https://www.youtube.com/results?search_query={encoded}",
            "wikipedia": f"https://ja.wikipedia.org/wiki/{encoded}"
        }

        return redirect(urls[site])

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)