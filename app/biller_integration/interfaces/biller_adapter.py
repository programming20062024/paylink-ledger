"""Common interface implemented by every biller adapter."""

from abc import ABC, abstractmethod
from typing import Any

from app.biller_integration.schemas.biller_responses import BillerResponse


class BillerAdapter(ABC):
    @abstractmethod
    def inquire(self, service_id: str, customer_inputs: dict[str, Any]) -> BillerResponse:
        """Check a bill or customer account with the biller."""
        raise NotImplementedError

    @abstractmethod
    def pay(self, payment_data: dict[str, Any]) -> BillerResponse:
        """Send a payment request to the biller."""
        raise NotImplementedError
