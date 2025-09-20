import random
from errors import TransientError, PermanentError

def process_data(data_id):
    """
    Simulates a job that processes data.
    It has two potential failure points.
    """
    print(f"[{data_id}] Starting to process data...")

    # First potential failure point: Simulates a transient API or network issue
    if random.random() < 0.6:  # 60% chance of failing initially
        print(f"[{data_id}] A transient issue occurred during stage 1.")
        raise TransientError("Failed to connect to the external service.")
    
    # Second potential failure point: Simulates a permanent, unrecoverable issue
    if data_id == "404-item":
        print(f"[{data_id}] The requested item was not found. This is a permanent error.")
        raise PermanentError("Item does not exist.")

    print(f"[{data_id}] Data processed successfully.")
    return True