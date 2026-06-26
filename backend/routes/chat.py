from flask import Blueprint, request, jsonify
from agents.qa_agent import ask_question

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/chat', methods=['POST'])
def chat():
    data = request.json
    answer = ask_question(data['question'])
    return jsonify({'response': answer})
