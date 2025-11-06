from flask import Blueprint, request, jsonify
from app.services.task_service import TaskService
from bson import ObjectId
import traceback

tasks_bp = Blueprint('tasks', __name__)
task_service = TaskService()

@tasks_bp.route('/', methods=['GET'])
def get_tasks():
    try:
        print("📥 GET /api/tasks/ request received")
        status = request.args.get('status')
        priority = request.args.get('priority')
        print(f"🔍 Filters - status: {status}, priority: {priority}")
        
        tasks = task_service.get_all_tasks(status, priority)
        print(f"✅ Found {len(tasks)} tasks")
        return jsonify(tasks)
        
    except Exception as e:
        print(f"❌ Error in get_tasks: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500

@tasks_bp.route('/<task_id>', methods=['GET'])
def get_task(task_id):
    try:
        print(f"📥 GET /api/tasks/{task_id} request received")
        task = task_service.get_task_by_id(task_id)
        if task:
            return jsonify(task)
        return jsonify({'error': 'Task not found'}), 404
    except Exception as e:
        print(f"❌ Error in get_task: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@tasks_bp.route('/', methods=['POST'])
def create_task():
    try:
        print("📥 POST /api/tasks/ request received")
        data = request.get_json()
        print(f"📝 Received data: {data}")
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        if not data.get('title'):
            return jsonify({'error': 'Title is required'}), 400
        
        task_id = task_service.create_task(data)
        print(f"✅ Task created with ID: {task_id}")
        return jsonify({'message': 'Task created successfully', 'task_id': str(task_id)}), 201
        
    except Exception as e:
        print(f"❌ Error in create_task: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500

@tasks_bp.route('/<task_id>', methods=['PUT'])
def update_task(task_id):
    try:
        print(f"📥 PUT /api/tasks/{task_id} request received")
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        updated = task_service.update_task(task_id, data)
        if updated:
            return jsonify({'message': 'Task updated successfully'})
        return jsonify({'error': 'Task not found'}), 404
    except Exception as e:
        print(f"❌ Error in update_task: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@tasks_bp.route('/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    try:
        print(f"📥 DELETE /api/tasks/{task_id} request received")
        deleted = task_service.delete_task(task_id)
        if deleted:
            return jsonify({'message': 'Task deleted successfully'})
        return jsonify({'error': 'Task not found'}), 404
    except Exception as e:
        print(f"❌ Error in delete_task: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500