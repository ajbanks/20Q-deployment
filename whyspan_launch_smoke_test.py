"""Temporary synthetic fixture for Whyspan's live PR acceptance test."""

MAX_RETRIES = 3


def submit_charge(gateway, order_id, amount):
    """Retry a synthetic payment request when the gateway returns no result."""
    for attempt in range(MAX_RETRIES):
        result = gateway.charge(order_id, amount)
        if result:
            return result
    return None
