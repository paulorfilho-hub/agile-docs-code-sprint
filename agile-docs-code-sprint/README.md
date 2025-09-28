# Agile Docs & Code Sprint — Conversor de Moedas (Python + unittest)

Este repositório implementa um **conversor de moedas** simples em Python, com **testes unitários** usando `unittest`, além de uma **documentação técnica** (Markdown) e um **fluxo de trabalho sugerido no Trello** para simular uma sprint Scrum.

## ✅ Funcionalidades
- Converter valores entre moedas pré-definidas (USD, EUR, BRL etc.).
- Precisão de **2 casas decimais** com arredondamento **half-up**.
- Design orientado a componentes: `RatesProvider` (fonte de taxas) e `CurrencyConverter` (lógica de conversão).
- **Interface de linha de comando (CLI)** simples para interação.

## 📦 Estrutura
```
agile-docs-code-sprint/
├── docs/
│   └── DOCUMENTACAO_TECNICA.md
├── src/
│   ├── __init__.py
│   ├── converter.py
│   ├── rates.py
│   └── ui.py
├── tests/
│   └── test_converter.py
└── README.md
```

## 🧪 Testes
Execute os testes com:
```bash
python -m unittest discover -s tests -v
```

## ▶️ Executar a CLI
```bash
python -m src.ui
```

## 🔧 Requisitos
- Python 3.10+ (recomendado)
- Sem dependências obrigatórias. Opcionalmente, `requests` caso você decida estender para uma API real.
  - Para instalar: `pip install requests`

> **Observação:** Para reprodutibilidade dos testes, usamos **taxas estáticas**. Para produção, você pode criar um `HttpRatesProvider` (exemplo esboçado em `rates.py`).

## 📋 Trello (sugestão de listas e cartões)
- **Listas:** Backlog · To Do · In Progress · Done
- **Cartões (Backlog):**
  - Definir critérios de aceitação
  - Escrever a documentação técnica
  - Desenvolver o código do conversor de moedas
  - Desenvolver os testes unitários
  - Revisão de código e documentação

## 📑 Critérios de Aceitação (exemplo)
- Selecionar moeda de origem e destino.
- Inserir valor da moeda de origem.
- Exibir valor convertido em **duas casas decimais**.
- Arredondamento **half-up**.
- Mensagens claras para entradas inválidas.

## 📝 Licença
Uso educacional.
