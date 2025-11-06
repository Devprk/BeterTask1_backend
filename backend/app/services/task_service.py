from app.database import get_db
from app.models import Task
from bson import ObjectId
from datetime import datetime

class TaskService:
    def __init__(self):
        self.db = get_db()
    
    def get_all_tasks(self, status=None, priority=None):
        try:
            query = {}
            if status:
                query['status'] = status
            if priority:
                query['priority'] = priority
            
            tasks = list(self.db.tasks.find(query).sort('created_at', -1))
            return [Task.serialize(task) for task in tasks]
        except Exception as e:
            print(f"Error in get_all_tasks: {e}")
            return []
    
    def get_task_by_id(self, task_id):
        try:
            task = self.db.tasks.find_one({'_id': ObjectId(task_id)})
            return Task.serialize(task)
        except Exception as e:
            print(f"Error in get_task_by_id: {e}")
            return None
    
    def create_task(self, data):
        try:
            task_data = Task.create(data)
            result = self.db.tasks.insert_one(task_data)
            return result.inserted_id
        except Exception as e:
            print(f"Error in create_task: {e}")
            raise
    
    def update_task(self, task_id, data):
        try:
            data = Task.update(data)
            result = self.db.tasks.update_one(
                {'_id': ObjectId(task_id)},
                {'$set': data}
            )
            return result.modified_count > 0
        except Exception as e:
            print(f"Error in update_task: {e}")
            return False
    
    def delete_task(self, task_id):
        try:
            # Delete the task and its associated comments
            result = self.db.tasks.delete_one({'_id': ObjectId(task_id)})
            if result.deleted_count > 0:
                self.db.comments.delete_many({'task_id': ObjectId(task_id)})
            return result.deleted_count > 0
        except Exception as e:
            print(f"Error in delete_task: {e}")
            return False