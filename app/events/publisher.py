PAYMENT_EVENTS_QUEUE = "payment.events"


def publish_event(event, broker, queue=PAYMENT_EVENTS_QUEUE):
    raise NotImplementedError