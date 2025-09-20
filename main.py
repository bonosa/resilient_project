import time
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from worker import process_data
from errors import TransientError, PermanentError
from config import RETRY_CONFIG

# --- The core of the solution: The retry wrapper/decorator ---
@retry(
    stop=stop_after_attempt(RETRY_CONFIG['stop_max_attempts']),
    wait=wait_exponential(
        multiplier=RETRY_CONFIG['wait_exponential_multiplier'],
        max=RETRY_CONFIG['wait_exponential_max']
    ),
    retry=retry_if_exception_type(TransientError),
    reraise=True # Re-raise the final exception if all retries fail
)
def resilient_job_runner(data_id):
    """
    This function wraps the core job, applying a retry policy
    only for specific, retriable errors.
    """
    print(f"--- Attempting job for '{data_id}' ---")
    try:
        process_data(data_id)
    except TransientError as e:
        print(f"Caught a transient error: '{e}'. Retrying...")
        raise e  # Re-raise to trigger the Tenacity retry
    except PermanentError as e:
        print(f"Caught a permanent error: '{e}'. NOT RETRYING.")
        raise e  # Do not retry, let the exception propagate
    except Exception as e:
        print(f"Caught an unexpected error: '{e}'. NOT RETRYING.")
        raise e # Let any other error propagate


if __name__ == "__main__":
    jobs_to_run = ["job-1", "job-2", "job-3", "404-item"]
    
    for job in jobs_to_run:
        print("\n" + "="*40)
        try:
            resilient_job_runner(job)
        except TransientError:
            print(f"Job '{job}' failed after {RETRY_CONFIG['stop_max_attempts']} attempts.")
        except PermanentError:
            print(f"Job '{job}' failed permanently and will not be retried.")
        except Exception as e:
            print(f"Job '{job}' failed with an unhandled exception: {e}")
            
    print("\n" + "="*40)
    print("Project run complete.")