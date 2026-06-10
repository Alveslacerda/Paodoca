import streamlit as st


class VisualizacaoPadaria:
    def __init__(self, controlador):

        self.controlador = controlador



    def exibir_dashboard(self):

       # Metodo principal da interface.
        st.title("Dashboard de Vendas da Padaria")
        st.write("Análise dos dados registrados no período.")

        self.exibir_filtro_periodo()

        if not self.controlador.possui_vendas_no_periodo():
            st.warning("Não existem vendas registradas no período selecionado.")
            st.stop()



        self.exibir_analise_geral()
        self.exibir_faturamento_por_grupo()
        self.exibir_participacao_por_grupo()
        self.exibir_top_produtos_por_faturamento()
        self.exibir_resultado_pao()
        self.exibir_faturamento_por_dia()
        self.exibir_resumo_faturamento_por_dia()
        self.exibir_faturamento_por_hora()
        self.exibir_vendas_filtradas()

    def exibir_analise_geral(self):
        # Exibe os principais indicadores gerais das vendas.


        # Solicita ao controller o dicionário com os indicadores gerais
        analise_geral = self.controlador.obter_analise_geral()

        # Cria quatro colunas lado a lado no dashboard
        coluna_1, coluna_2, coluna_3, coluna_4 = st.columns(4)

        # Mostra o faturamento total registrado
        coluna_1.metric(
            label="Faturamento total",
            value=f"R$ {analise_geral['faturamento_total']:.2f}"
        )

        # Mostra quantas vendas diferentes foram registradas
        coluna_2.metric(
            label="Total de vendas",
            value=f"{analise_geral['total_vendas']:.0f}"
        )

        # Mostra a quantidade somada de itens vendidos
        coluna_3.metric(
            label="Quantidade vendida",
            value=f"{analise_geral['quantidade_total_vendida']:.2f}"
        )

        # Mostra o valor médio gasto por venda
        coluna_4.metric(
            label="Ticket médio",
            value=f"R$ {analise_geral['ticket_medio']:.2f}"
        )



    def exibir_faturamento_por_grupo(self):
        """
        Exibe o faturamento total de cada grupo de produto
        em um gráfico de barras com opção para ordenamento
        """

        # Solicita ao controller o faturamento por grupo
        faturamento_por_grupo = self.controlador.obter_faturamento_por_grupo()

        st.subheader("Faturamento por grupo de produto")

        # Cria um seletor para definir a ordem do gráfico
        ordenacao = st.radio(
            "Ordenar valores:",
            ["Crescente", "Decrescente"],
            horizontal=True
        )

        # Aplica a ordenação escolhida pelo usuário
        if ordenacao == "Crescente":
            faturamento_ordenado = faturamento_por_grupo.sort_values(
                ascending=True
            )
        else:
            faturamento_ordenado = faturamento_por_grupo.sort_values(
                ascending=False
            )

        # Mostra o gráfico já ordenado
        st.bar_chart(faturamento_ordenado, sort=False) # O sort vem padrao True. False para usar o st.radio



    def exibir_top_produtos_por_faturamento(self):

        st.subheader("Produtos com maior faturamento")

        # Permite escolher quantos produtos serão mostrados
        limite = st.selectbox(
            "Quantidade de produtos exibidos:",
            [5, 10, 15, 20],
            index=1
        )

        # Solicita ao controller apenas a quantidade escolhida
        top_produtos = self.controlador.obter_top_produtos_por_faturamento(
            limite
        )

        # Ordena do menor para o maior apenas para apresentação visual.
        # Em gráfico horizontal, o maior valor ficará visualmente em destaque.
        top_produtos_ordenados = top_produtos.sort_values(
            ascending=True
        )

        # Exibe o gráfico horizontal respeitando a ordem definida acima
        st.bar_chart(
            top_produtos_ordenados,
            horizontal=True,
            sort=False
        )



    def exibir_resultado_pao(self):
        """
        Exibe os indicadores financeiros do Pão Francês.

        Essa seção é separada da análise geral porque somente
        o pão possui custo confiável para cálculo de lucro.
        """

        # Solicita ao controller os resultados financeiros do pão
        resultado_pao = self.controlador.obter_resultado_pao()

        # Solicita o percentual que o pão representa
        # dentro do faturamento total registrado
        participacao_pao = (
            self.controlador
            .obter_participacao_pao_no_faturamento()
        )

        st.subheader("Resultado financeiro do Pão Francês")

        # Primeira linha de indicadores
        coluna_1, coluna_2, coluna_3 = st.columns(3)

        coluna_1.metric(
            label="Faturamento do pão",
            value=f"R$ {resultado_pao['faturamento_pao']:.2f}"
        )

        coluna_2.metric(
            label="Quantidade vendida",
            value=f"{resultado_pao['quantidade_pao']:.0f}"
        )

        coluna_3.metric(
            label="Custo total ajustado",
            value=f"R$ {resultado_pao['custo_total_pao']:.2f}"
        )

        # Segunda linha de indicadores
        coluna_4, coluna_5, coluna_6 = st.columns(3)

        coluna_4.metric(
            label="Lucro total ajustado",
            value=f"R$ {resultado_pao['lucro_total_pao']:.2f}"
        )

        coluna_5.metric(
            label="Margem percentual",
            value=f"{resultado_pao['margem_percentual_pao']:.2f}%"
        )

        coluna_6.metric(
            label="Participação no faturamento total",
            value=f"{participacao_pao:.2f}%"
        )



    def exibir_faturamento_por_dia(self):
        """
        Exibe a evolução do faturamento registrado ao longo dos dias.

        O model já agrupou as vendas por dia.
        A view apenas solicita o resultado ao controller
        e transforma os dados em um gráfico de linha.
        """

        # Solicita ao controller o faturamento agrupado por dia
        faturamento_por_dia = self.controlador.obter_faturamento_por_dia()

        st.subheader("Evolução do faturamento por dia")

        # O índice da Series contém os dias.
        # Os valores representam o faturamento diário.
        st.line_chart(faturamento_por_dia)



    def exibir_resumo_faturamento_por_dia(self):

        #Solicita ao controller o resumo já calculado pelo model
        resumo_dia = self.controlador.obter_resumo_faturamento_por_dia()

        # Cria três colunas lado a lado
        coluna_1, coluna_2, coluna_3 = st.columns(3)

        # Exibe o dia com maior faturamento
        coluna_1.metric(
            label=f"Melhor dia: {resumo_dia['melhor_dia']}",
            value=f"R$ {resumo_dia['maior_faturamento']:.2f}"
        )

        # Exibe o dia com menor faturamento
        coluna_2.metric(
            label=f"Pior dia: {resumo_dia['pior_dia']}",
            value=f"R$ {resumo_dia['menor_faturamento']:.2f}"
        )

        # Exibe a média diária do período
        coluna_3.metric(
            label="Média diária",
            value=f"R$ {resumo_dia['media_diaria']:.2f}"
        )



    def exibir_faturamento_por_hora(self):

        # Solicita ao controller o faturamento agrupado por hora
        faturamento_por_hora = self.controlador.obter_faturamento_por_hora()

        st.subheader("Faturamento por hora do dia")

        # Mostra as horas em ordem cronológica.
        # sort=False impede que o Streamlit reorganize as barras
        # automaticamente pelo eixo categórico.
        st.bar_chart(
            faturamento_por_hora,
            sort=False
        )



    def exibir_filtro_periodo(self):

        # Solicita ao controller os limites da base
        intervalo_datas = self.controlador.obter_intervalo_datas()

        data_inicial_disponivel = intervalo_datas["data_inicial"]
        data_final_disponivel = intervalo_datas["data_final"]

        st.sidebar.subheader("Filtros")

        # Como o valor inicial é uma tupla com duas datas,
        # o Streamlit cria um seletor de intervalo.
        periodo_selecionado = st.sidebar.date_input(
            "Período analisado:",
            value=(
                data_inicial_disponivel,
                data_final_disponivel),
            min_value=data_inicial_disponivel,
            max_value=data_final_disponivel
        )

        # Durante a seleção, o usuário pode ter escolhido
        # somente a primeira data do intervalo.
        if len(periodo_selecionado) == 2:
            data_inicial, data_final = periodo_selecionado

            self.controlador.aplicar_filtro_periodo(
                data_inicial,
                data_final
            )
        else:
            st.sidebar.warning(
                "Selecione a data inicial e a data final."
            )

            # Impede que o dashboard continue exibindo
            # dados do período completo enquanto o filtro
            # ainda está incompleto.
            st.stop()



    def exibir_participacao_por_grupo(self):

        # Solicita ao controller os percentuais já calculados
        participacao_por_grupo = (
            self.controlador.obter_participacao_por_grupo()
        )

        st.subheader("Participação dos grupos no faturamento")

        # Percorre a Series retornada pelo controller.
        # O índice contém o nome do grupo.
        # O valor contém o percentual correspondente.
        for grupo, percentual in participacao_por_grupo.items():
            st.write(f"**{grupo}:** {percentual:.2f}%")



    def exibir_vendas_filtradas(self):
        """
        Exibe os registros detalhados pertencentes
        ao período selecionado pelo usuário.

        A tabela fica dentro de uma seção recolhível
        para não poluir visualmente o dashboard.
        """

        # Solicita ao controller uma cópia da base filtrada
        vendas_filtradas = self.controlador.obter_vendas_filtradas()

        # Cria uma seção que pode ser aberta ou fechada pelo usuário
        with st.expander("Ver registros detalhados do período"):
            st.write(
                f"Quantidade de linhas exibidas: {vendas_filtradas.shape[0]}"
            )

            # Exibe a tabela de forma interativa
            st.dataframe(
                vendas_filtradas,
                hide_index=True
            )