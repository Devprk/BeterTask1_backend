
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Add your database name at the end before the query parameters
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb+srv://pkumar10022000singh:pkumar10022000singh@cluster0.2hfuc.mongodb.net/taskmanager?retryWrites=true&w=majority&appName=Cluster0')
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}