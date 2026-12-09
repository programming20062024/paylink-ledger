from dataclasses import dataclass


@dataclass
class SendResult:
    status: str
    attempts: int


def send_with_retry(send, message, max_retries=3):
    attempts = 0
    while attempts <= max_retries:
        attempts += 1
        try:
            send(message)
        except Exception:
            continue
        return SendResult(status="delivered", attempts=attempts)
    return SendResult(status="undelivered", attempts=attempts)