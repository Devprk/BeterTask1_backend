from datetime import datetime
from bson import ObjectId

class Task:
    @staticmethod
    def create(data):
        data['created_at'] = datetime.now()
        data['updated_at'] = datetime.now()
        return data
    
    @staticmethod
    def update(data):
        data['updated_at'] = datetime.now()
        return data
    
    @staticmethod
    def serialize(task):
        if not task:
            return None
        
        task['_id'] = str(task['_id'])
        if 'due_date' in task and task['due_date']:
            task['due_date'] = task['due_date'].isoformat()
        if 'created_at' in task:
            task['created_at'] = task['created_at'].isoformat()
        if 'updated_at' in task:
            task['updated_at'] = task['updated_at'].isoformat()
        return task

class Comment:
    @staticmethod
    def create(data):
        data['created_at'] = datetime.now()
        return data
    
    @staticmethod
    def serialize(comment):
        if not comment:
            return None
        
        comment['_id'] = str(comment['_id'])
        comment['task_id'] = str(comment['task_id'])
        if 'created_at' in comment:
            comment['created_at'] = comment['created_at'].isoformat()
        return comment