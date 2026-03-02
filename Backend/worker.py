import multiprocessing
import os
import sys

# Monkey patch multiprocessing for Windows before any RQ imports
if sys.platform == 'win32':
    try:
        multiprocessing.set_start_method('spawn', force=True)
    except RuntimeError:
        pass
    
    # Also patch the get_context function to avoid fork lookups
    original_get_context = multiprocessing.get_context
    def patched_get_context(method='spawn'):
        if method == 'fork':
            method = 'spawn'
        return original_get_context(method)
    multiprocessing.get_context = patched_get_context

import redis
from rq import Worker, Queue

# Configure Redis connection
redis_conn = redis.Redis(host='localhost', port=6379, db=0)

# Define which queues this worker should process
listen = ['rooftop_detection']

if __name__ == '__main__':
    # Create required directories
    os.makedirs("temp", exist_ok=True)
    os.makedirs("results", exist_ok=True)
    
    # Start the worker
    queues = [Queue(name, connection=redis_conn) for name in listen]
    worker = Worker(queues, connection=redis_conn)
    print(f"Worker started, listening to queues: {listen}")
    worker.work()