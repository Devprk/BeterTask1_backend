from flask import Blueprint, request, jsonify
from app.services.comment_service import CommentService

comments_bp = Blueprint('comments', __name__)
comment_service = CommentService()

@comments_bp.route('/task/<task_id>', methods=['GET'])
def get_comments_for_task(task_id):
    try:
        comments = comment_service.get_comments_by_task_id(task_id)
        return jsonify(comments)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/', methods=['POST'])
def create_comment():
    try:
        data = request.get_json()
        if not data or not data.get('content') or not data.get('task_id'):
            return jsonify({'error': 'Content and task_id are required'}), 400
        
        comment_id = comment_service.create_comment(data)
        return jsonify({'message': 'Comment created successfully', 'comment_id': str(comment_id)}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/<comment_id>', methods=['PUT'])
def update_comment(comment_id):
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        updated = comment_service.update_comment(comment_id, data)
        if updated:
            return jsonify({'message': 'Comment updated successfully'})
        return jsonify({'error': 'Comment not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/<comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    try:
        deleted = comment_service.delete_comment(comment_id)
        if deleted:
            return jsonify({'message': 'Comment deleted successfully'})
        return jsonify({'error': 'Comment not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500