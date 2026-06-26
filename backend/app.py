from flask import Flask
from routes.chat import chat_bp
from routes.summarize import summarize_bp
from routes.notes import notes_bp

app = Flask(__name__)

app.register_blueprint(chat_bp)
app.register_blueprint(summarize_bp)
app.register_blueprint(notes_bp)

if __name__ == "__main__":
    app.run(debug=True)
