from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Dict


@dataclass(frozen=True)
class RatesSnapshot:
    """Snapshot de taxas relativas a USD.

    Exemplo: {"USD": 1, "BRL": 5.10, "EUR": 0.92}
    Significa: 1 USD = 5.10 BRL; 1 USD = 0.92 EUR.
    """
    rates: Dict[str, Decimal]
    base: str = "USD"

    def get(self, currency: str) -> Decimal:
        try:
            return self.rates[currency.upper()]
        except KeyError:
            raise ValueError(f"Moeda não suportada: {currency}")


class RatesProvider:
    """Interface de provedor de taxas."""
    def snapshot(self) -> RatesSnapshot:
        raise NotImplementedError


class StaticRatesProvider(RatesProvider):
    """Provedor de taxas estáticas para testes e execução offline."""
    def __init__(self, rates: Dict[str, float] | Dict[str, Decimal] | None = None):
        default = {"USD": Decimal("1"), "BRL": Decimal("5.10"), "EUR": Decimal("0.92")}
        self._rates = {k.upper(): (Decimal(str(v)) if not isinstance(v, Decimal) else v)
                       for k, v in (rates or default).items()}

    def snapshot(self) -> RatesSnapshot:
        return RatesSnapshot(self._rates)

# Exemplo de extensão HTTP (descomentando e adicionando 'requests' ao ambiente)
# class HttpRatesProvider(RatesProvider):
#     def __init__(self, url: str = "https://api.exchangerate.host/latest?base=USD"):
#         self.url = url
#     def snapshot(self) -> RatesSnapshot:
#         import requests
#         r = requests.get(self.url, timeout=10)
#         r.raise_for_status()
#         data = r.json()
#         rates = {k.upper(): Decimal(str(v)) for k, v in data["rates"].items()}
#         rates["USD"] = Decimal("1")  # garantir base
#         return RatesSnapshot(rates)
