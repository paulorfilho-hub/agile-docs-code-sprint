# Documentação Técnica — Conversor de Moedas

## 1. Descrição da funcionalidade
Conversão de valores monetários entre moedas pré-definidas (USD, EUR, BRL, etc.), com precisão de 2 casas decimais e arredondamento half‑up. O sistema foi desenhado para separar **fonte de taxas** da **lógica de conversão**, permitindo substituição futura por APIs externas.

## 2. Diagrama de Fluxo (Mermaid)
```mermaid
flowchart TD
  A[Usuário inicia CLI] --> B[Seleciona moeda origem e destino]
  B --> C[Informa valor]
  C --> D[Converter: validação de moeda/valor]
  D --> E[RatesProvider: obter taxa relativa a USD]
  E --> F[Converter: cross-rate via USD]
  F --> G[Arredondar para 2 casas (half-up)]
  G --> H[Exibir resultado]
  D -->|Erro| X[Mensagem de erro]
```

## 3. Interfaces necessárias
- **Entrada:** stdin (CLI).
- **Saída:** stdout (CLI).

## 4. Armazenamento
- Não há persistência obrigatória. As taxas estáticas residem em memória (dicionário).

## 5. APIs/Serviços externos
- **Opcional:** provedor HTTP para buscar taxas em serviços públicos (ex.: exchangerate.host). Este projeto inclui um _stub_ `HttpRatesProvider` (comentado) para extensão.

## 6. Critérios de Aceitação (testáveis)
1. Permitir selecionar moedas de origem e destino suportadas.
2. Permitir inserir o valor da moeda de origem.
3. Exibir o valor convertido com **2 casas decimais**, arredondamento **half-up**.
4. Mensagens claras para moedas não suportadas e valores inválidos (negativos ou não numéricos).
5. Converter corretamente via taxa cruzada (referência USD).

## 7. Decisões de Projeto
- **Decimal** para evitar erros binários de ponto flutuante.
- **Rounding HALF_UP** para aderir ao critério de aceitação.
- **Cross-rate via USD** simplifica o modelo de dados (tabela de uma coluna).

## 8. Testes
- Conversões conhecidas (ex.: 10 USD → BRL).
- Conversões cruzadas (ex.: 100 BRL → EUR).
- Validações (moeda inválida, valor negativo, arredondamento).
- Cobertura executável com `python -m unittest -v`.

## 9. Roadmap (sugestão)
- Adicionar `HttpRatesProvider` com cache e _fallback_ para estático.
- Suporte a mais moedas e localizações (i18n).
- Interface gráfica (Tkinter) ou web (FastAPI).
- Pipeline CI (GitHub Actions).

## 10. Referências
- Pressman & Maxim (2021). *Engenharia de Software*.
- Larman (2007). *UML e Padrões*.
- Scrum Guide (Schwaber & Sutherland).
```

