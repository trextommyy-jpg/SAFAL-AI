

from flask import Flask, render_template_string, send_from_directory

app = Flask(__name__)
@app.route("/googlec029c6fc44e35910.html")
def google_verify():
    return send_from_directory(
        ".",
        "googlec029c6fc44e35910.html")
    

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/coding")
def coding():
    return "<h1>SAFAL AI - Coding Academy</h1><p>Python, Java and C++ courses coming soon!</p><a href='/'>Back Home</a>"

@app.route("/assistant")
def assistant():
    return "<h1>SAFAL AI - Learning Assistant</h1><p>Your AI learning assistant will be added here!</p><a href='/'>Back Home</a>"

if __name__ == "__main__":
    app.run(debug=True)
