# Dashboard de Vendas da Padaria

Projeto acadêmico desenvolvido em Python para análise de dados de vendas de uma padaria.

A aplicação utiliza Streamlit para apresentar indicadores, gráficos e filtros interativos a partir de uma planilha Excel.

## Funcionalidades

* Faturamento total
* Total de vendas registradas
* Quantidade total vendida
* Ticket médio
* Faturamento por grupo de produto
* Participação percentual por grupo
* Ranking de produtos por faturamento
* Resultado financeiro do Pão Francês
* Evolução do faturamento por dia
* Melhor dia, pior dia e média diária
* Faturamento por hora
* Filtro por intervalo de datas
* Exibição dos registros filtrados

## Observação sobre os dados

A análise de faturamento utiliza todos os produtos registrados.

A análise de custo, lucro e margem utiliza somente o produto **Pão Francês**, pois os custos dos demais produtos não estão cadastrados de forma confiável na planilha original.

Para o Pão Francês, foi considerado o custo unitário ajustado de **R$ 0,75**.

## Estrutura do projeto

```text
Paodoca/
├── assets/
│   └── Detalhada.xlsx
├── controller/
│   └── controller.py
├── model/
│   └── model_padaria.py
├── scripts/
│   └── exploracao.py
├── view/
│   └── view.py
├── main.py
├── requirements.txt
└── README.md
```

## Como executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Depois execute:

```bash
streamlit run main.py
```
