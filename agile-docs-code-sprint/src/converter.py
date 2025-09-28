from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP, InvalidOperation, localcontext
from .rates import RatesProvider, StaticRatesProvider


class CurrencyConverter:
    def __init__(self, provider: RatesProvider | None = None):
        self.provider = provider or StaticRatesProvider()

    @staticmethod
    def _to_decimal(value) -> Decimal:
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError):
            raise ValueError("Valor inválido para conversão.")

    def convert(self, amount, from_currency: str, to_currency: str) -> Decimal:
        amt = self._to_decimal(amount)
        if amt < 0:
            raise ValueError("Valor não pode ser negativo.")
        snap = self.provider.snapshot()
        from_rate = snap.get(from_currency)
        to_rate = snap.get(to_currency)

        if from_rate <= 0 or to_rate <= 0:
            raise ValueError("Taxas devem ser positivas.")

        # Cross-rate via USD
        with localcontext() as ctx:
            ctx.prec = 28
            usd_value = amt / from_rate
            result = usd_value * to_rate
            # arredondamento half-up para 2 casas
            return result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
