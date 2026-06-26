from flask import Blueprint, request, jsonify
from agents.notes_generator import generate_notes

notes_bp = Blueprint('notes', __name__)

@notes_bp.route('/notes', methods=['POST'])
def notes():
    notes = generate_notes(request.json['text'])
    return jsonify({'notes': notes})
