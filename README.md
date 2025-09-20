# Resilient Job Runner
This project  example uses the tenacity library, a professional and widely-used choice for handling retries in Python. It's much cleaner and more reliable than building the logic from scratch.

Project Structure
/resilient_project
|-- __init__.py
|-- main.py
|-- worker.py
|-- errors.py
|-- config.py
|-- requirements.txt

This project demonstrates a robust, architecture-first approach to adding retry logic for background jobs. It uses the `tenacity` library to handle transient failures gracefully, while correctly identifying and failing on permanent errors.

### How It Works

1.  **Separation of Concerns:** The core business logic is in `worker.py`. The retry logic is in a dedicated `resilient_job_runner` function in `main.py`, which acts as a wrapper. This keeps the code clean and maintainable.
2.  **Configurable Retries:** The retry policy (max attempts, back-off strategy) is centrally managed in `config.py`.
3.  **Targeted Retries:** The `@retry` decorator is configured to only retry specific exceptions (`TransientError`), ensuring it doesn't waste resources on permanent issues like a `PermanentError` (e.g., a "404 Not Found" issue).
4.  **Exponential Back-off:** The `wait_exponential` strategy ensures that the delay between each failed attempt increases, preventing a "thundering herd" problem and giving the external service time to recover.

### To Run the Project

1.  Clone the repository.
2.  Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the main script:
    ```bash
    python main.py
    ```

You will see a mix of successful jobs, jobs that succeed after a few retries, and a job that fails immediately because the error is permanent. This is exactly the behavior a bullet-proof system s