from __future__ import annotations

from .converter import CurrencyConverter
from .rates import StaticRatesProvider


def main():
    print("=== Conversor de Moedas (CLI) ===")
    provider = StaticRatesProvider()  # troque por HttpRatesProvider() se desejar API
    conv = CurrencyConverter(provider)

    supported = sorted(provider.snapshot().rates.keys())
    print(f"Moedas suportadas: {', '.join(supported)}\n")

    try:
        from_cur = input("Moeda de origem (ex.: USD): ").strip().upper()
        to_cur = input("Moeda de destino (ex.: BRL): ").strip().upper()
        amount_str = input("Valor a converter: ").strip()

        value = conv.convert(amount_str, from_cur, to_cur)
        print(f"\n{amount_str} {from_cur} = {value} {to_cur}")
    except Exception as e:
        print(f"Erro: {e}")


if __name__ == "__main__":
    main()
