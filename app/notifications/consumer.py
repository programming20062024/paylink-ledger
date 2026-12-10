import logging

from app.events.publisher import PAYMENT_EVENTS_QUEUE
from app.notifications.handler import handle_payment_event

logger = logging.getLogger(__name__)


def start_notification_consumer(broker, channels, queue=PAYMENT_EVENTS_QUEUE):
    def on_message(body):
        try:
            handle_payment_event(body, channels)
        except (ValueError, KeyError):
            logger.warning("Ignoring an unreadable payment event")

    broker.subscribe(queue, on_message)