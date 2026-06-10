import pandas as pd



class ModeloPadaria:
    def __init__(self, caminho_planilha):

        self.caminho_planilha = caminho_planilha

        # Guarda a planilha original, sem alterações
        self.df_original = self.carregar_dados()

        # planilhas já tratadas
        self.df_limpo = self.limpar_dados()
        self.df_vendas = self.df_limpo.copy()
        self.df_pao = self.preparar_dados_pao()
        self.df_vendas_filtradas = self.df_vendas.copy()
        self.df_pao_filtrado = self.df_pao.copy()



    def carregar_dados(self):

        df = pd.read_excel(self.caminho_planilha)
        return df



    def limpar_dados(self):

        df = self.df_original.copy()

        df = df.dropna(subset=['Data']).copy() # para remover linha sem data

        #Linhas que devem ser numericas e estao como object
        colunas_valores = [
            "Quant.",
            "Preço custo total",
            "Preço de venda",
            "Preço de venda total",
            "Margem lucro",
            "Acréscimo global"
        ]

        # Converte cada coluna da lista para tipo numérico
        for coluna in colunas_valores:
            df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

        # Retorna o DataFrame limpo
        return df



    def preparar_dados_pao(self):

        df_pao = self.df_limpo[
            self.df_limpo["Produto nome"] == "Pão Francês"
            ].copy()

        # Define o custo unitário correto do pão
        custo_unitario_pao = 0.75

        # Cria uma coluna com o custo unitário ajustado
        df_pao["Custo unitário ajustado"] = custo_unitario_pao

        # Calcula o custo total ajustado
        df_pao["Custo total ajustado"] = (
                df_pao["Quant."] * df_pao["Custo unitário ajustado"]
        )

        # Calcula o lucro ajustado
        df_pao["Lucro ajustado"] = (
                df_pao["Preço de venda total"] - df_pao["Custo total ajustado"]
        )

        return df_pao



    def calcular_faturamento_total(self):

        return self.df_vendas_filtradas["Preço de venda total"].sum()



    def calcular_total_vendas(self):

        return self.df_vendas_filtradas["Cód. venda"].nunique()



    def calcular_quantidade_total_vendida(self):

        return self.df_vendas_filtradas["Quant."].sum()



    def calcular_ticket_medio(self):

        faturamento_total = self.calcular_faturamento_total()
        total_vendas = self.calcular_total_vendas()

        # Evita divisão por zero caso o usuário selecione
        # um período sem vendas registradas.
        if total_vendas == 0:
            return 0

        return faturamento_total / total_vendas


    def calcular_faturamento_por_grupo(self):

        faturamento_por_grupo = (
            self.df_vendas_filtradas
            .groupby("Produto grupo")["Preço de venda total"]
            .sum()
            .sort_values(ascending=False)
        )

        return faturamento_por_grupo

    def calcular_participacao_por_grupo(self):

        faturamento_por_grupo = self.calcular_faturamento_por_grupo()
        faturamento_total = self.calcular_faturamento_total()

        # Evita divisão por zero quando o período
        # não possui faturamento registrado.
        if faturamento_total == 0:
            return faturamento_por_grupo * 0

        return (faturamento_por_grupo / faturamento_total) * 100



    def calcular_top_produtos_por_faturamento(self, limite=10):

        top_produtos =(
            self.df_vendas_filtradas
            .groupby("Produto nome")["Preço de venda total"]
            .sum()
            .sort_values(ascending=False)
            .head(limite)
        )

        return top_produtos



    def calcular_resultado_pao(self):

        faturamento_pao = self.df_pao_filtrado["Preço de venda total"].sum()
        quantidade_pao = self.df_pao_filtrado["Quant."].sum()
        custo_total_pao = self.df_pao_filtrado["Custo total ajustado"].sum()
        lucro_total_pao = self.df_pao_filtrado["Lucro ajustado"].sum()

        # Evita divisão por zero quando não há venda de pão
        # dentro do período selecionado.
        if faturamento_pao == 0:
            margem_percentual_pao = 0
        else:
            margem_percentual_pao = (
                                            lucro_total_pao / faturamento_pao
                                    ) * 100

        return {
            "faturamento_pao": faturamento_pao,
            "quantidade_pao": quantidade_pao,
            "custo_total_pao": custo_total_pao,
            "lucro_total_pao": lucro_total_pao,
            "margem_percentual_pao": margem_percentual_pao
        }



    def calcular_faturamento_por_dia(self):
        """
        A coluna Data possui data e horário.
        Por isso, criamos uma coluna auxiliar chamada Dia,
        contendo apenas a data.
        """

        df = self.df_vendas_filtradas.copy()

        # Cria uma coluna apenas com a data, sem o horário
        df["Dia"] = df["Data"].dt.date

        faturamento_por_dia = (
            df
            .groupby("Dia")["Preço de venda total"]
            .sum()
            .sort_index()
        )

        return faturamento_por_dia

    def calcular_resumo_faturamento_por_dia(self):

        faturamento_por_dia = self.calcular_faturamento_por_dia()

        # Verifica se o período selecionado não possui vendas.
        # Uma Series vazia não tem melhor ou pior dia.
        if faturamento_por_dia.empty:
            return {
                "melhor_dia": "Sem dados",
                "maior_faturamento": 0,
                "pior_dia": "Sem dados",
                "menor_faturamento": 0,
                "media_diaria": 0
            }

        melhor_dia = faturamento_por_dia.idxmax()
        maior_faturamento = faturamento_por_dia.max()

        pior_dia = faturamento_por_dia.idxmin()
        menor_faturamento = faturamento_por_dia.min()

        media_diaria = faturamento_por_dia.mean()

        return {
            "melhor_dia": melhor_dia,
            "maior_faturamento": maior_faturamento,
            "pior_dia": pior_dia,
            "menor_faturamento": menor_faturamento,
            "media_diaria": media_diaria
        }



    def calcular_participacao_pao_no_faturamento(self):

        faturamento_total = self.calcular_faturamento_total()

        resultado_pao = self.calcular_resultado_pao()
        faturamento_pao = resultado_pao["faturamento_pao"]

        # Evita divisão por zero quando o período
        # não possui nenhuma venda registrada.
        if faturamento_total == 0:
            return 0

        return (faturamento_pao / faturamento_total) * 100


    def calcular_faturamento_por_hora(self):

        df = self.df_vendas_filtradas.copy()

        # Cria uma coluna com a hora da venda
        df["Hora"] = df["Data"].dt.hour

        faturamento_por_hora = (
            df
            .groupby("Hora")["Preço de venda total"]
            .sum()
            .sort_index()
        )

        return faturamento_por_hora



    def obter_intervalo_datas(self):

        data_inicial = self.df_vendas["Data"].dt.date.min()
        data_final = self.df_vendas["Data"].dt.date.max()

        return {
            "data_inicial": data_inicial,
            "data_final": data_final
        }



    def filtrar_vendas_por_periodo(self, data_inicial, data_final):
        """
        Retorna uma cópia da base de vendas contendo apenas
        os registros dentro do período informado.

        Parâmetros:
        data_inicial -> primeiro dia incluído no filtro
        data_final   -> último dia incluído no filtro
        """

        # Impede que o metodo receba um intervalo impossível,
        # como uma data inicial posterior à data final.
        if data_inicial > data_final:
            raise ValueError(
                "A data inicial não pode ser posterior à data final."
            )

        # A coluna Data possui data e horário.
        # O .dt.date considera apenas o dia durante a comparação.
        filtro_periodo = self.df_vendas["Data"].dt.date.between(
            data_inicial,
            data_final
        )

        # Retorna somente as linhas que estão dentro do intervalo.
        # Usamos copy() para criar uma base independente.
        vendas_filtradas = self.df_vendas[filtro_periodo].copy()

        return vendas_filtradas

    def aplicar_filtro_periodo(self, data_inicial, data_final):
        """
        Atualiza as bases ativas de análise conforme o período informado.

        A base completa é preservada.
        Apenas as bases usadas nos cálculos do dashboard são alteradas.
        """

        # Filtra a base geral de vendas usando o método já criado
        self.df_vendas_filtradas = self.filtrar_vendas_por_periodo(
            data_inicial,
            data_final
        )

        # Filtra também a base específica do Pão Francês
        # para que os indicadores financeiros do pão acompanhem
        # o período escolhido pelo usuário.
        filtro_pao = self.df_pao["Data"].dt.date.between(
            data_inicial,
            data_final
        )

        self.df_pao_filtrado = self.df_pao[filtro_pao].copy()

    def possui_vendas_no_periodo(self):

        # Verifica se existem vendas dentro do período ativo.

        return not self.df_vendas_filtradas.empty



    def obter_vendas_filtradas(self):
        """
        Retorna uma cópia das vendas pertencentes
        ao período ativo do dashboard.

        A cópia evita que outras partes do sistema
        alterem acidentalmente a base armazenada no model.
        """

        return self.df_vendas_filtradas.copy()