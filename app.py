"""
PDF Editor — Python/Flask version
Serves the PDF editor at http://localhost:5000
All PDF logic runs client-side (pdf.js + fabric.js + pdf-lib).
Flask is only responsible for serving the HTML.

Usage:
    pip install flask
    python app.py
"""

from flask import Flask, render_template
import webbrowser
import threading
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("pdf-editor.html")

if __name__ == "__main__":
    port = 5000

    # Auto-open browser after a short delay so the server is ready
    def open_browser():
        webbrowser.open(f"http://localhost:{port}")

    threading.Timer(1.0, open_browser).start()

    print(f"\n  PDF Editor running at http://localhost:{port}")
    print("  Press Ctrl+C to stop.\n")
    app.run(port=port, debug=False)
