import pymongo
from datetime import datetime

# MongoDB Connection
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["smart_assistant"]

# Logging decorator
def log_activity(func):
    def wrapper(*args, **kwargs):
        try:
            print(f"[LOG] Running {func.__name__} at {datetime.now()}")
            result = func(*args, **kwargs)
            return result
        except Exception as e:
            print(f"[ERROR] {e}")
    return wrapper
