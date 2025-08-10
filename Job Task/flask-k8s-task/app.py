from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head><title>Apexo Labs App</title></head>
        <body style="text-align:center; font-family:Arial;">
            <h1>Hello from Apexo Labs 🚀</h1>
            <img src="/static/apexo-logo.jpeg" alt="Apexo Labs" width="200">
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
