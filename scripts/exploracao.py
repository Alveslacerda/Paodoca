from itertools import groupby

import pandas as pd

df = pd.read_excel("../assets/Detalhada.xlsx")

# print(df.head())
# print(df.info())
# print(df.columns)
# print(df.isna().sum())

# print(10*'*****')
# print("\nLINHAS COM DATA VAZIA:")
# print(df[df["Data"].isna()])
# print(df.tail(10))

# print(10*'*****')
# print('Agora retirando as datas em branco')
df= df.dropna(subset=["Data"]).copy()

# print(df.shape)
# print(df.tail())
# print(df.isna().sum())

# print(df[[
#     "Quant.",
#     "Preço custo total",
#     "Preço de venda",
#     "Preço de venda total",
#     "Margem lucro",
#     "Acréscimo global"
# ]].head(10))
#
# print(df[[
#     "Quant.",
#     "Preço custo total",
#     "Preço de venda",
#     "Preço de venda total",
#     "Margem lucro",
#     "Acréscimo global"
# ]].dtypes)

#-------------------------------
#Analisar o tipo das colunas

colunas_valores = [
    "Quant.",
    "Preço custo total",
    "Preço de venda",
    "Preço de venda total",
    "Margem lucro",
    "Acréscimo global"
]

# for coluna in colunas_valores:
#     print(f"\nCOLUNA: {coluna}")
#     print(df[coluna].apply(type).value_counts())
# ----------------------------------------------

# Converter as colunas para tipo numerico
for coluna in colunas_valores:
    df[coluna] = pd.to_numeric(df[coluna], errors='coerce')

#print(df[colunas_valores].dtypes)
#print(df[colunas_valores].isna().sum())




#---------Inicio da separação------------
#A partir daqui vamos fazer as analises de vendas
df_vendas = df.copy()

#dataframe apenas com as informações do pao
df_pao = df[df["Produto nome"] == "Pão Francês"].copy()
print("Total de linhas em df_pao:", df_pao.shape[0])


print(10*"-------")
# Confirma quais produtos existem dentro de df_pao
# O correto é aparecer apenas "Pão Francês"
print("\nProdutos dentro de df_pao:")
print(df_pao["Produto nome"].value_counts())

# Confirma quais produtos existem dentro de df_pao
# O correto é aparecer apenas "Pão Francês"
print("\nProdutos dentro de df_pao:")
print(df_pao["Produto nome"].value_counts())

# Confirma quais grupos aparecem dentro de df_pao
print("\nGrupos dentro de df_pao:")
print(df_pao["Produto grupo"].value_counts())

print(10*"-------")
# Calculo do faturamento total usando as vendas
faturamento_total = df_vendas["Preço de venda total"].sum()
# Vamos contar quantas vendas unicas existem
total_vendas = df_vendas["Cód. venda"].nunique()
# Quantidade de itens vendidos
quantidade_total_itens_vendidos = df_vendas["Quant."].sum()
# Calcula o ticket médio aproximado por venda
ticket_medio = faturamento_total / total_vendas

print("\nANÁLISE GERAL DAS VENDAS")
print(f"Faturamento total: {faturamento_total:.2f}")
print(f"Total de vendas: {total_vendas:.2f}", )
print(f"Quantidade total vendida: {quantidade_total_itens_vendidos:.2f}")
print(f"Ticket médio: {ticket_medio:.2f}" )




# ==========================
print("ANÁLISE 2: FATURAMENTO POR GRUPO")
# ==========================

# Agrupa a base pela coluna "Produto grupo"
# Para cada grupo, soma o "Preço de venda total"
faturamento_por_grupo = (
    df_vendas
    .groupby("Produto grupo")["Preço de venda total"]
    .sum()
    .sort_values(ascending=False)
)

# Exibe o resultado
print("\nFATURAMENTO POR GRUPO DE PRODUTO")
print(faturamento_por_grupo)
print(f"Faturamento total: {faturamento_total:.2f}")

inativos = df[df_vendas["Produto grupo"]=="INATIVOS"]["Produto nome"].unique()
print(f"Inativos: {inativos}")




# ==========================
print('ANÁLISE 3: PARTICIPAÇÃO POR GRUPO')
# ==========================

# Calculo da participação em % de cada grupo no faturamento total
participacao_por_grupo = (faturamento_por_grupo / faturamento_total) * 100

print("\nPARTICIPAÇÃO DE CADA GRUPO NO FATURAMENTO TOTAL")

for grupo in faturamento_por_grupo.index:
    valor = faturamento_por_grupo[grupo] # Adiciona o grupo a variavel valor
    percentual = participacao_por_grupo[grupo] # Adiciona o valor da % a variavel percentual
    print(f"Grupo {grupo}:R$ {valor:.2f} | {percentual:.2f}%")




#====================
print("ANALISE 4: PRODUTOS COM MAIOR FATURAMENTO")
#=====================

# Agrupando os vendas pelo nome do produto
# depois somar o valor vendido por produto
print("Faturamento por produto")
faturamento_por_produto = (
    df_vendas
    .groupby("Produto nome")["Preço de venda total"]
    .sum()
    .sort_values(ascending=False)
)
print(faturamento_por_produto.head(10))
print("Faturamento por grupo e produto")

faturamento_por_gp_produto = (
    df_vendas
    .groupby(["Produto grupo","Produto nome"])["Preço de venda total"]
    .sum()
    .sort_values(ascending=False)
)
print(faturamento_por_gp_produto.head(10))
print(10*"=====")




# ==========================
print("AJUSTE DO CUSTO DO PÃO")
# ==========================

custo_pao = 0.75

# Nova coluna com o preço ajustado
df_pao["Preço de custo"] = custo_pao

#calculo do custo total correto
df_pao["Preço de custo total"] = df_pao["Preço de custo"] * df_pao["Quant."]

#calculo da margem de lucro correta

df_pao["Lucro"] = df_pao["Preço de venda total"] - df_pao["Preço de custo total"]

# Mostrar a mudança das tabelas

print("\n AJUSTE NO CUSTO DO PÃO")

print(df_pao[[
    "Produto nome",
    "Quant.",
    "Preço de venda total",
    "Preço de custo",
    "Preço de custo total",
    "Lucro",
]].head(10))
print(10*"=====")




# ==========================
print("ANÁLISE 5: RESULTADO FINANCEIRO DO PÃO FRANCÊS")
# ==========================

# Soma o faturamento total apenas do Pão Francês
faturamento_pao = df_pao["Preço de venda total"].sum()

# Soma a quantidade total vendida de Pão Francês
quantidade_pao = df_pao["Quant."].sum()

# Soma o custo total ajustado do Pão Francês
custo_total_pao = df_pao["Preço de custo total"].sum()

# Soma o lucro total ajustado do Pão Francês
lucro_total_pao = df_pao["Lucro"].sum()

# Calcula a margem percentual geral do pão
margem_percentual_pao = (lucro_total_pao / faturamento_pao) * 100


print(f"Faturamento do pão: R$ {faturamento_pao:.2f}")
print(f"Quantidade vendida de pão: {quantidade_pao:.2f}")
print(f"Custo total do pão: R$ {custo_total_pao:.2f}")
print(f"Lucro total do pão: R$ {lucro_total_pao:.2f}")
print(f"Margem percentual do pão: {margem_percentual_pao:.2f}%")




# ==========================
print("ANÁLISE 6: PARTICIPAÇÃO DO PÃO NO FATURAMENTO TOTAL")
# ==========================

participacao_pao_no_faturamento = (faturamento_pao / faturamento_total) * 100

print(f"Faturamento total da padaria: R$ {faturamento_total:.2f}")
print(f"Faturamento do Pão Francês: R$ {faturamento_pao:.2f}")
print(f"Participação do Pão Francês no faturamento total: {participacao_pao_no_faturamento:.2f}%")




# ==========================
print("ANÁLISE 7: FATURAMENTO POR DIA")
# ==========================

# Fazer a separação da coluna Data para dia

df_vendas["Dia"] = df_vendas["Data"].dt.date
df_vendas["Horario"] = df_vendas["Data"].dt.hour

#Faturamento por dia
faturamento_por_dia = (
        df_vendas
        .groupby("Dia")["Preço de venda total"]
        .sum()
        .sort_index()
)

print('FATURAMENTO POR DIA:')
print(faturamento_por_dia.head(10))
print("Horarios separados da data")
print(df_vendas["Horario"])


#############################
print("Resumo do faturamento")
#############################

# Dia com maior faturamento
melhor_dia = faturamento_por_dia.idxmax() # idxmax() pega o indice (no caso dia) que possui maior valor atrelado
maior_faturamento_dia = faturamento_por_dia.max() #max() pega o maior valor do melhor dia

# Descobre o dia com menor faturamento
pior_dia = faturamento_por_dia.idxmin()
menor_faturamento_dia = faturamento_por_dia.min()

# Calcula a média de faturamento por dia
media_faturamento_diario = faturamento_por_dia.mean()

print("\nRESUMO DO FATURAMENTO POR DIA")
print(f"Melhor dia: {melhor_dia} | R$ {maior_faturamento_dia:.2f}")
print(f"Pior dia: {pior_dia} | R$ {menor_faturamento_dia:.2f}")
print(f"Média diária de faturamento: R$ {media_faturamento_diario:.2f}")




###############################
print("Faturamento do pao por dia ")
###############################

df_pao["Dia"] = df_vendas["Data"].dt.date
df_pao["Horario"] = df_vendas["Data"].dt.hour

faturamento_por_dia_pao = (
        df_pao
        .groupby("Dia")["Preço de venda total"]
        .sum()
        .sort_index()
)

# Melhor dia do pão
melhor_dia_pao = faturamento_por_dia_pao.idxmax()
melhor_faturamento_pao = faturamento_por_dia_pao.max()

# Pior dia pao
pior_dia_pao = faturamento_por_dia_pao.idxmin()
pior_faturamento_pao = faturamento_por_dia_pao.min()

# Calcula a média de faturamento por dia
media_faturamento_diario_pao = faturamento_por_dia_pao.mean()


print("\nRESUMO DO FATURAMENTO DO PAO POR DIA")
print(f"Melhor dia: {melhor_dia_pao} | R$ {melhor_faturamento_pao:.2f}")
print(f"Pior dia: {pior_dia_pao} | R$ {pior_faturamento_pao:.2f}")
print(f"Média diária de faturamento: R$ {media_faturamento_diario_pao:.2f}")


