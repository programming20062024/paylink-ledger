"""Return the adapter selected by biller name."""

from app.biller_integration.interfaces.biller_adapter import BillerAdapter


class AdapterFactory:
    def __init__(self, adapters: dict[str, BillerAdapter]):
        self.adapters = {name.lower(): adapter for name, adapter in adapters.items()}

    def get_adapter(self, biller_name: str) -> BillerAdapter:
        try:
            return self.adapters[biller_name.lower()]
        except KeyError:
            raise ValueError(f"Unknown biller: {biller_name}") from None
