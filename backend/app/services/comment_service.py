from app.database import get_db
from app.models import Comment
from bson import ObjectId

class CommentService:
    def __init__(self):
        self.db = get_db()
    
    def get_comments_by_task_id(self, task_id):
        try:
            comments = list(self.db.comments.find({'task_id': ObjectId(task_id)}).sort('created_at', 1))
            return [Comment.serialize(comment) for comment in comments]
        except:
            return []
    
    def create_comment(self, data):
        try:
            data['task_id'] = ObjectId(data['task_id'])
            comment_data = Comment.create(data)
            result = self.db.comments.insert_one(comment_data)
            return result.inserted_id
        except:
            return None
    
    def update_comment(self, comment_id, data):
        try:
            result = self.db.comments.update_one(
                {'_id': ObjectId(comment_id)},
                {'$set': data}
            )
            return result.modified_count > 0
        except:
            return False
    
    def delete_comment(self, comment_id):
        try:
            result = self.db.comments.delete_one({'_id': ObjectId(comment_id)})
            return result.deleted_count > 0
        except:
            return False