import unittest
import os
import sys
from dotenv import load_dotenv

# Add the parent directory to the path so we can import app
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from app import create_app
from app.database import get_db
import json

# Load environment variables
load_dotenv()

class TaskTestCase(unittest.TestCase):
    def setUp(self):
        # Use test database for testing
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['MONGO_URI'] = 'mongodb+srv://pkumar10022000singh:pkumar10022000singh@cluster0.2hfuc.mongodb.net/test_taskmanager?retryWrites=true&w=majority'
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db = get_db()
            # Clear test data
            db.tasks.delete_many({})
            db.comments.delete_many({})
    
    def test_create_task(self):
        """Test creating a new task"""
        task_data = {
            'title': 'Test Task',
            'description': 'Test Description',
            'status': 'todo',
            'priority': 'medium'
        }
        
        response = self.client.post('/api/tasks/', 
                                  data=json.dumps(task_data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertIn('task_id', data)
        self.assertIn('message', data)
        self.assertEqual(data['message'], 'Task created successfully')
    
    def test_get_tasks(self):
        """Test getting all tasks"""
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
    
    def test_get_single_task(self):
        """Test getting a single task by ID"""
        # First create a task
        task_data = {
            'title': 'Test Task for Get',
            'description': 'Test Description',
            'status': 'todo',
            'priority': 'high'
        }
        
        create_response = self.client.post('/api/tasks/', 
                                         data=json.dumps(task_data),
                                         content_type='application/json')
        create_data = json.loads(create_response.data)
        task_id = create_data['task_id']
        
        # Then get the task
        response = self.client.get(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Test Task for Get')
        self.assertEqual(data['priority'], 'high')
    
    def test_update_task(self):
        """Test updating a task"""
        # First create a task
        task_data = {
            'title': 'Task to Update',
            'description': 'Original Description',
            'status': 'todo',
            'priority': 'low'
        }
        
        create_response = self.client.post('/api/tasks/', 
                                         data=json.dumps(task_data),
                                         content_type='application/json')
        create_data = json.loads(create_response.data)
        task_id = create_data['task_id']
        
        # Update the task
        update_data = {
            'title': 'Updated Task',
            'status': 'in-progress',
            'priority': 'high'
        }
        
        response = self.client.put(f'/api/tasks/{task_id}',
                                 data=json.dumps(update_data),
                                 content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['message'], 'Task updated successfully')
    
    def test_delete_task(self):
        """Test deleting a task"""
        # First create a task
        task_data = {
            'title': 'Task to Delete',
            'description': 'Will be deleted',
            'status': 'todo',
            'priority': 'medium'
        }
        
        create_response = self.client.post('/api/tasks/', 
                                         data=json.dumps(task_data),
                                         content_type='application/json')
        create_data = json.loads(create_response.data)
        task_id = create_data['task_id']
        
        # Delete the task
        response = self.client.delete(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['message'], 'Task deleted successfully')
        
        # Verify task is deleted
        get_response = self.client.get(f'/api/tasks/{task_id}')
        self.assertEqual(get_response.status_code, 404)
    
    def test_create_task_invalid_data(self):
        """Test creating a task with invalid data"""
        # Missing title
        invalid_data = {
            'description': 'No title provided',
            'status': 'todo'
        }
        
        response = self.client.post('/api/tasks/', 
                                  data=json.dumps(invalid_data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_get_nonexistent_task(self):
        """Test getting a task that doesn't exist"""
        response = self.client.get('/api/tasks/nonexistentid123')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)

    def tearDown(self):
        """Clean up after each test"""
        with self.app.app_context():
            db = get_db()
            db.tasks.delete_many({})
            db.comments.delete_many({})

if __name__ == '__main__':
    unittest.main()