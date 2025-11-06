from app.database import db
from datetime import datetime

def load_sample_data():
    # Clear existing data
    db.tasks.delete_many({})
    db.comments.delete_many({})

    # Sample tasks
    tasks = [
        {
            'title': 'Complete project documentation',
            'description': 'Write comprehensive documentation for the Task Manager API',
            'status': 'in-progress',
            'priority': 'high',
            'due_date': datetime(2024, 2, 15),
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        },
        {
            'title': 'Setup CI/CD pipeline',
            'description': 'Configure GitHub Actions for automated testing and deployment',
            'status': 'todo',
            'priority': 'medium',
            'due_date': datetime(2024, 2, 20),
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        },
        {
            'title': 'Design user interface',
            'description': 'Create wireframes and mockups for the frontend',
            'status': 'completed',
            'priority': 'low',
            'due_date': datetime(2024, 2, 10),
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        }
    ]
    
    # Insert tasks and get their IDs
    task_ids = db.tasks.insert_many(tasks).inserted_ids
    
    # Sample comments
    comments = [
        {
            'task_id': task_ids[0],
            'content': 'Make sure to include API endpoints documentation',
            'author': 'John Doe',
            'created_at': datetime.now()
        },
        {
            'task_id': task_ids[0],
            'content': 'Add examples for each endpoint',
            'author': 'Jane Smith',
            'created_at': datetime.now()
        },
        {
            'task_id': task_ids[1],
            'content': 'Consider using Docker for containerization',
            'author': 'Mike Johnson',
            'created_at': datetime.now()
        }
    ]
    
    db.comments.insert_many(comments)
    print("Sample data loaded successfully!")

if __name__ == '__main__':
    from app import create_app
    app = create_app()
    with app.app_context():
        load_sample_data()