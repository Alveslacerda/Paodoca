from controller.controller import ControladorPadaria
from datetime import date

controlador = ControladorPadaria("assets/Detalhada.xlsx")

analise_geral = controlador.obter_analise_geral()

print("\nTESTE DO CONTROLLER - ANÁLISE GERAL")
print(f"Faturamento total: R$ {analise_geral['faturamento_total']:.2f}")
print(f"Total de vendas: {analise_geral['total_vendas']:.0f}")
print(f"Quantidade total vendida: {analise_geral['quantidade_total_vendida']:.2f}")
print(f"Ticket médio: R$ {analise_geral['ticket_medio']:.2f}")

print("\nFATURAMENTO POR GRUPO")

faturamento_por_grupo = controlador.obter_faturamento_por_grupo()

for grupo, valor in faturamento_por_grupo.items():
    print(f"{grupo}: R$ {valor:.2f}")


print("\nPARTICIPAÇÃO POR GRUPO")

participacao_por_grupo = controlador.obter_participacao_por_grupo()

for grupo, percentual in participacao_por_grupo.items():
    print(f"{grupo}: {percentual:.2f}%")


print("\nTOP 10 PRODUTOS POR FATURAMENTO")

top_produtos = controlador.obter_top_produtos_por_faturamento()

for produto, valor in top_produtos.items():
    print(f"{produto}: R$ {valor:.2f}")


print("\nRESULTADO FINANCEIRO DO PÃO FRANCÊS")

resultado_pao = controlador.obter_resultado_pao()

print(f"Faturamento do pão: R$ {resultado_pao['faturamento_pao']:.2f}")
print(f"Quantidade vendida de pão: {resultado_pao['quantidade_pao']:.0f}")
print(f"Custo total do pão: R$ {resultado_pao['custo_total_pao']:.2f}")
print(f"Lucro total do pão: R$ {resultado_pao['lucro_total_pao']:.2f}")
print(f"Margem percentual do pão: {resultado_pao['margem_percentual_pao']:.2f}%")


print("\nPARTICIPAÇÃO DO PÃO NO FATURAMENTO TOTAL")

participacao_pao = controlador.obter_participacao_pao_no_faturamento()

print(f"Participação do Pão Francês: {participacao_pao:.2f}%")


print("\nFATURAMENTO POR DIA")

faturamento_por_dia = controlador.obter_faturamento_por_dia()

for dia, valor in faturamento_por_dia.items():
    print(f"{dia}: R$ {valor:.2f}")


print("\nRESUMO DO FATURAMENTO POR DIA")

resumo_dia = controlador.obter_resumo_faturamento_por_dia()

print(
    f"Melhor dia: {resumo_dia['melhor_dia']} "
    f"| R$ {resumo_dia['maior_faturamento']:.2f}"
)

print(
    f"Pior dia: {resumo_dia['pior_dia']} "
    f"| R$ {resumo_dia['menor_faturamento']:.2f}"
)

print(f"Média diária: R$ {resumo_dia['media_diaria']:.2f}")


print("\nFATURAMENTO POR HORA")

faturamento_por_hora = controlador.obter_faturamento_por_hora()

for hora, valor in faturamento_por_hora.items():
    print(f"{hora}h: R$ {valor:.2f}")


print("\nINTERVALO DE DATAS DISPONÍVEL")

intervalo_datas = controlador.obter_intervalo_datas()

print(f"Data inicial: {intervalo_datas['data_inicial']}")
print(f"Data final: {intervalo_datas['data_final']}")

print("\nTESTE DO FILTRO PELO CONTROLLER")

controlador.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

analise_filtrada = controlador.obter_analise_geral()

print(f"Faturamento filtrado: R$ {analise_filtrada['faturamento_total']:.2f}")
print(f"Total de vendas filtradas: {analise_filtrada['total_vendas']:.0f}")
print(f"Quantidade vendida filtrada: {analise_filtrada['quantidade_total_vendida']:.2f}")
print(f"Ticket médio filtrado: R$ {analise_filtrada['ticket_medio']:.2f}")

print("\nTESTE: EXISTEM VENDAS NO PERÍODO?")

controlador.aplicar_filtro_periodo(
    date(2026, 3, 15),
    date(2026, 3, 24)
)

print(controlador.possui_vendas_no_periodo())

print("\nVENDAS FILTRADAS PELO CONTROLLER")

vendas_filtradas = controlador.obter_vendas_filtradas()

print(vendas_filtradas.shape)
print(vendas_filtradas.head())