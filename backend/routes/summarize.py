from flask import Blueprint, request, jsonify
from agents.summarizer import summarize_text

summarize_bp = Blueprint('summarize', __name__)

@summarize_bp.route('/summarize', methods=['POST'])
def summarize():
    summary = summarize_text(request.json['text'])
    return jsonify({'summary': summary})
