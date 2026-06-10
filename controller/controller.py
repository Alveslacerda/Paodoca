from model.model_padaria import ModeloPadaria


class ControladorPadaria:
    def __init__(self, caminho_planilha):

        self.modelo = ModeloPadaria(caminho_planilha)



    def obter_analise_geral(self):

        analise_geral = {
            "faturamento_total": self.modelo.calcular_faturamento_total(),
            "total_vendas": self.modelo.calcular_total_vendas(),
            "quantidade_total_vendida": self.modelo.calcular_quantidade_total_vendida(),
            "ticket_medio": self.modelo.calcular_ticket_medio()
        }

        return analise_geral



    def obter_faturamento_por_grupo(self):

        return self.modelo.calcular_faturamento_por_grupo()



    def obter_participacao_por_grupo(self):

        return self.modelo.calcular_participacao_por_grupo()



    def obter_top_produtos_por_faturamento(self, limite=10):

        return self.modelo.calcular_top_produtos_por_faturamento(limite)



    def obter_resultado_pao(self):

        return self.modelo.calcular_resultado_pao()



    def obter_participacao_pao_no_faturamento(self):

        return self.modelo.calcular_participacao_pao_no_faturamento()



    def obter_faturamento_por_dia(self):

        return self.modelo.calcular_faturamento_por_dia()



    def obter_resumo_faturamento_por_dia(self):

        return self.modelo.calcular_resumo_faturamento_por_dia()



    def obter_faturamento_por_hora(self):

        return self.modelo.calcular_faturamento_por_hora()



    def obter_intervalo_datas(self):

        return self.modelo.obter_intervalo_datas()



    def aplicar_filtro_periodo(self, data_inicial, data_final):

        self.modelo.aplicar_filtro_periodo(
            data_inicial,
            data_final
        )

    def possui_vendas_no_periodo(self):

        return self.modelo.possui_vendas_no_periodo()



    def obter_vendas_filtradas(self):
        """
        Solicita ao model uma cópia das vendas
        pertencentes ao período ativo.

        O controller apenas repassa os dados.
        """

        return self.modelo.obter_vendas_filtradas()