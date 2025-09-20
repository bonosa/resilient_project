class TransientError(Exception):
    """An error that is temporary and can be retried."""
    pass

class PermanentError(Exception):
    """An error that cannot be resolved by retrying."""
    pass