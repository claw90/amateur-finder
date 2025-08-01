from flask import Flask, request, render_template, redirect
import os
import tempfile
import mimetypes

# IMPORTANT:
# This file is a Flask backend server script. Do NOT place it inside a React frontend project directory.
# Run this file on its own with `python app.py` from the correct backend folder.

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    search_input = request.form.get("search_input", "")
    external_link = request.form.get("external_link", "")
    uploaded_file = request.files.get("media_file", None)

    result = ""

    if uploaded_file and uploaded_file.filename != "":
        temp_dir = tempfile.mkdtemp()
        file_path = os.path.join(temp_dir, uploaded_file.filename)
        uploaded_file.save(file_path)

        file_type = "video" if uploaded_file.mimetype.startswith("video") else "image"
        print(f"📂 Uploaded file saved: {file_path} (type: {file_type})")

        result = f"🔍 Reverse searching {file_type}: {uploaded_file.filename}"

    elif external_link:
        print(f"🌐 External file: {external_link}")
        result = f"🔗 Searching by external link: {external_link}"

    elif search_input:
        print(f"📝 Text/URL input: {search_input}")
        result = f"💬 Searching using text input: {search_input}"

    else:
        result = "⚠️ No input provided."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
