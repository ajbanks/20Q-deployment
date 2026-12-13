# Synthetic static-analysis fixture for the Whyspan preview; never execute.
def retry_payment(gateway, payment_id, attempts=3):
    for _ in range(attempts):
        gateway.charge(payment_id)
