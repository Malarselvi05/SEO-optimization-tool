# app.py

from flask import Flask, render_template, request, send_file
from main import main as seo_main  # Importing from main.py

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    files_ready = False
    if request.method == "POST":
        url = request.form.get("url")
        description = request.form.get("description")

        seo_main(url, description)
        files_ready = True

    return render_template("index.html", files_ready=files_ready)

@app.route("/download/<filename>")
def download(filename):
    return send_file(filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
