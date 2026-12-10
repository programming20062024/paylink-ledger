from app.events.publisher import PAYMENT_EVENTS_QUEUE


def start_notification_consumer(broker, channels, queue=PAYMENT_EVENTS_QUEUE):
    raise NotImplementedError