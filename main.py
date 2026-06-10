from controller.controller import ControladorPadaria
from view.view import VisualizacaoPadaria


# Caminho da planilha usada pelo projeto
CAMINHO_PLANILHA = "assets/Detalhada.xlsx"


# Cria o controller.
# Ao ser criado, ele também cria o model e carrega os dados.
controlador = ControladorPadaria(CAMINHO_PLANILHA)


# Cria a view e entrega o controller para ela.
# Assim, a view consegue solicitar os dados sem acessar o model diretamente.
visualizacao = VisualizacaoPadaria(controlador)


# Inicia a construção da interface.
visualizacao.exibir_dashboard()