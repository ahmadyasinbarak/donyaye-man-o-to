from flask import Flask, render_template
import os

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "donyaye-man-o-to-secret-2026"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.errorhandler(404)
def not_found(error):
    return "صفحه مورد نظر پیدا نشد.", 404

@app.errorhandler(500)
def server_error(error):
    return "خطای داخلی سرور رخ داده است.", 500

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )