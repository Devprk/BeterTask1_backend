from pymongo import MongoClient
from flask import current_app
import urllib.parse

client = None
db = None

def init_db(app):
    global client, db
    try:
        print(f"🔗 Connecting to MongoDB with URI: {app.config['MONGO_URI'][:50]}...")
        client = MongoClient(app.config['MONGO_URI'], serverSelectionTimeoutMS=5000)
        
        # Test the connection
        client.admin.command('ping')
        print("✅ Successfully connected to MongoDB!")
        
        # Extract database name from URI
        mongo_uri = app.config['MONGO_URI']
        parsed_uri = urllib.parse.urlparse(mongo_uri)
        
        # Get database name from path
        db_name = 'taskmanager'  # default
        if parsed_uri.path and parsed_uri.path != '/':
            db_name = parsed_uri.path.split('/')[1]
        
        # Remove query parameters if any
        if '?' in db_name:
            db_name = db_name.split('?')[0]
        
        print(f"📁 Using database: {db_name}")
        db = client[db_name]
        
        # Create collections if they don't exist
        collections = db.list_collection_names()
        if 'tasks' not in collections:
            db.create_collection('tasks')
        if 'comments' not in collections:
            db.create_collection('comments')
        
        # Create indexes
        db.tasks.create_index('status')
        db.tasks.create_index('priority')
        db.tasks.create_index('due_date')
        db.comments.create_index('task_id')
        
        print("✅ Database initialized successfully!")
        
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        print("💡 Check your MongoDB connection string and network connectivity")
        raise

def get_db():
    if db is None:
        raise RuntimeError("Database not initialized")
    return db