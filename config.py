# Central configuration for retry behavior
RETRY_CONFIG = {
    'stop_max_attempts': 3,
    'wait_exponential_multiplier': 1,
    'wait_exponential_max': 10,
}