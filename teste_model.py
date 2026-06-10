from model.model_padaria import ModeloPadaria


modelo = ModeloPadaria("assets/Detalhada.xlsx")

print("\n========== TESTE DO MODEL ==========")

print("\nANÁLISE GERAL")
print(f"Faturamento total: R$ {modelo.calcular_faturamento_total():.2f}")
print(f"Total de vendas: {modelo.calcular_total_vendas():.0f}")
print(f"Quantidade total vendida: {modelo.calcular_quantidade_total_vendida():.2f}")
print(f"Ticket médio: R$ {modelo.calcular_ticket_medio():.2f}")

print("\nFATURAMENTO POR GRUPO")
print(modelo.calcular_faturamento_por_grupo())

print("\nPARTICIPAÇÃO POR GRUPO")
participacao_por_grupo = modelo.calcular_participacao_por_grupo()

for grupo, percentual in participacao_por_grupo.items():
    print(f"{grupo}: {percentual:.2f}%")

print("\nTOP 10 PRODUTOS POR FATURAMENTO")
top_produtos = modelo.calcular_top_produtos_por_faturamento()

for produto, valor in top_produtos.items():
    print(f"{produto}: R$ {valor:.2f}")

print("\nRESULTADO FINANCEIRO DO PÃO FRANCÊS")
resultado_pao = modelo.calcular_resultado_pao()

print(f"Faturamento do pão: R$ {resultado_pao['faturamento_pao']:.2f}")
print(f"Quantidade vendida de pão: {resultado_pao['quantidade_pao']:.2f}")
print(f"Custo total do pão: R$ {resultado_pao['custo_total_pao']:.2f}")
print(f"Lucro total do pão: R$ {resultado_pao['lucro_total_pao']:.2f}")
print(f"Margem percentual do pão: {resultado_pao['margem_percentual_pao']:.2f}%")

print("\nPARTICIPAÇÃO DO PÃO NO FATURAMENTO TOTAL")
participacao_pao = modelo.calcular_participacao_pao_no_faturamento()
print(f"Participação do Pão Francês: {participacao_pao:.2f}%")

print("\nRESUMO DO FATURAMENTO POR DIA")
resumo_dia = modelo.calcular_resumo_faturamento_por_dia()

print(f"Melhor dia: {resumo_dia['melhor_dia']} | R$ {resumo_dia['maior_faturamento']:.2f}")
print(f"Pior dia: {resumo_dia['pior_dia']} | R$ {resumo_dia['menor_faturamento']:.2f}")
print(f"Média diária: R$ {resumo_dia['media_diaria']:.2f}")

print("\nFATURAMENTO POR HORA")
faturamento_por_hora = modelo.calcular_faturamento_por_hora()

for hora, valor in faturamento_por_hora.items():
    print(f"{hora}h: R$ {valor:.2f}")

print("\nINTERVALO DE DATAS DISPONÍVEL")

intervalo_datas = modelo.obter_intervalo_datas()

print(f"Data inicial: {intervalo_datas['data_inicial']}")
print(f"Data final: {intervalo_datas['data_final']}")

from datetime import date


print("\nTESTE DO FILTRO POR PERÍODO")

vendas_filtradas = modelo.filtrar_vendas_por_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

print(f"Quantidade de linhas filtradas: {vendas_filtradas.shape[0]}")
print(f"Primeira data: {vendas_filtradas['Data'].min()}")
print(f"Última data: {vendas_filtradas['Data'].max()}")


from datetime import date

print("\nTESTE DAS BASES ATIVAS")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

print("Linhas da base completa:", modelo.df_vendas.shape[0])
print("Linhas da base filtrada:", modelo.df_vendas_filtradas.shape[0])

print("Linhas de pão na base completa:", modelo.df_pao.shape[0])
print("Linhas de pão na base filtrada:", modelo.df_pao_filtrado.shape[0])

print("\nANÁLISE GERAL COM FILTRO")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

print(f"Faturamento filtrado: R$ {modelo.calcular_faturamento_total():.2f}")
print(f"Total de vendas filtradas: {modelo.calcular_total_vendas():.0f}")
print(f"Quantidade vendida filtrada: {modelo.calcular_quantidade_total_vendida():.2f}")
print(f"Ticket médio filtrado: R$ {modelo.calcular_ticket_medio():.2f}")


print("\nFATURAMENTO POR GRUPO COM FILTRO")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

print(modelo.calcular_faturamento_por_grupo())

print("\nPARTICIPAÇÃO POR GRUPO COM FILTRO")

for grupo, percentual in modelo.calcular_participacao_por_grupo().items():
    print(f"{grupo} -> {percentual:.2f}%")


from datetime import date

print("\nTOP PRODUTOS COM FILTRO")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

for produto, valor in modelo.calcular_top_produtos_por_faturamento().items():
    print(f"{produto} -> R$ {valor:.2f}")


from datetime import date

print("\nRESULTADO DO PÃO COM FILTRO")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

resultado_pao = modelo.calcular_resultado_pao()

print(f"Faturamento do pão: R$ {resultado_pao['faturamento_pao']:.2f}")
print(f"Quantidade vendida: {resultado_pao['quantidade_pao']:.2f}")
print(f"Custo total: R$ {resultado_pao['custo_total_pao']:.2f}")
print(f"Lucro total: R$ {resultado_pao['lucro_total_pao']:.2f}")
print(f"Margem percentual: {resultado_pao['margem_percentual_pao']:.2f}%")

print("\nFATURAMENTO POR DIA COM FILTRO")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

for dia, valor in modelo.calcular_faturamento_por_dia().items():
    print(f"{dia} -> R$ {valor:.2f}")

print("\nRESUMO DIÁRIO COM FILTRO")

resumo = modelo.calcular_resumo_faturamento_por_dia()

print(
    f"Melhor dia: {resumo['melhor_dia']} "
    f"| R$ {resumo['maior_faturamento']:.2f}"
)

print(
    f"Pior dia: {resumo['pior_dia']} "
    f"| R$ {resumo['menor_faturamento']:.2f}"
)

print(f"Média diária: R$ {resumo['media_diaria']:.2f}")

print("\nFATURAMENTO POR HORA COM FILTRO")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

for hora, valor in modelo.calcular_faturamento_por_hora().items():
    print(f"{hora}h -> R$ {valor:.2f}")

from datetime import date


print("\nTESTE: EXISTEM VENDAS NO PERÍODO?")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

print(modelo.possui_vendas_no_periodo())


print("\nVENDAS FILTRADAS")

vendas_filtradas = modelo.obter_vendas_filtradas()

print(vendas_filtradas.shape)
print(vendas_filtradas.head())

print("\nTESTE DE PERÍODO SEM VENDAS")

modelo.aplicar_filtro_periodo(
    date(2026, 3, 14),
    date(2026, 3, 14)
)

print("Possui vendas:", modelo.possui_vendas_no_periodo())
print("Participação do pão:", modelo.calcular_participacao_pao_no_faturamento())
print("Participação por grupo:")
print(modelo.calcular_participacao_por_grupo())

print("Resumo diário:")
print(modelo.calcular_resumo_faturamento_por_dia())