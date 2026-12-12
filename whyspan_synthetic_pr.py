"""Temporary synthetic fixture for Whyspan public PR acceptance."""

def retry_count(attempts: int) -> int:
    return attempts + 2

def next_retry(attempts: int) -> int:
    return retry_count(attempts)
