import os
import time
import pyautogui
from PIL import Image

pyautogui.FAILSAFE = True


class Kdspy:
    """
    Ações executadas na extensão KDSpy.
    ------------------------------------------------
    OBS: PARA FUNCIONAR, JANELA DO CHROME TEM QUE
    ESTAR SEMPRE VISÍVEL!!
    ------------------------------------------------
    Infelizmente não encontrei alternativa para
    abrir a extensão que não fosse usar o pyautogui
    ------------------------------------------------
    """
    def __init__(self):
        self._buttons = {
           'extension'      : ".\\classes\\kdspy_buttons\\extension.png",
           'logo'           : ".\\classes\\kdspy_buttons\\big_logo.png",
           'export'         : ".\\classes\\kdspy_buttons\\export.png",
           'best_sellers'   : ".\\classes\\kdspy_buttons\\best_sellers",
           'pull_results'   : ".\\classes\\kdspy_buttons\\pull_results.png",
           'word_cloud'     : ".\\classes\\kdspy_buttons\\word_cloud.png",
           'keywords_search': ".\\classes\\kdspy_buttons\\keywords_search.png",
           'salvar'         : ".\\classes\\kdspy_buttons\\salvar.png",
        }
        self._red_signal    = os.path.abspath(".\\classes\\kdspy_buttons\\1red.png")
        self._yellow_signal = os.path.abspath(".\\classes\\kdspy_buttons\\2yellow.png")
        self._green_signal  = os.path.abspath(".\\classes\\kdspy_buttons\\3green.png")
        self._pixel_coord   = (9,15)


    def _press_button(self, button, dur_mov, loading_sec):
        """
        Aperta um botão.

        Args:
        -----
        dur_mov: float
            duração do movimento do mouse até o alvo.

        loading_sec: float
            tempo de espera após o procedimento ser
            executado
        """
        location = pyautogui.locateOnScreen(button)
        pyautogui.moveTo(location, duration = dur_mov)
        pyautogui.click()
        time.sleep(loading_sec)
        return self


    def action(self, ID = 'open', dur_mov = 0.5, loading_sec=0.1, times_pressing_pull_results=0):
        """
        Performa uma ação.

        Args:
        -----
        ID: str
            Entrada de uma das seguintes ações:
            > 'open' : abre o KDSpy.
            > 'close': fecha o KDSpy.
            > 'export': aperta o botão 'export' da tela principal do KDSpy.
            > 'best_sellers': aperta o botão 'best_sellers'.
            > 'pull_results': aperta o botão 'pull_results'.
            > 'word_cloud': aperta o botão 'word_cloud'.
            > 'keywords_search': aperta o botão 'keywords_search' (lupa).
            > 'salvar': aperta o botão 'salvar' na cx de diálogo de download.

        dur_mov: float
            duração do movimento do mouse até o alvo.

        loading_sec: float
            tempo de espera após o procedimento ser
            executado

        times_pressing_pull_results: int
            quantidade de vezes que o botão 'pull_results' será
            apertado. Default = 0
        """
        if ID not in self._buttons.keys() and not any(['open','close']):
            raise Exception("Escolha uma 'ID' válida, ver docstring.")

        elif ID == 'open':
            button = os.path.abspath(self._buttons['extension'])
            self._press_button(button, dur_mov, loading_sec)
            return

        elif ID =='close':
            try:
                logo_figure   = os.path.abspath(self._buttons['logo'])
                logo_location = pyautogui.locateOnScreen(logo_figure)
                assert logo_location != None
                button = os.path.abspath(self._buttons['extension'])
                return self._press_button(button, dur_mov, loading_sec)
            except:
                print("talvez o kdspy não esteja aberto")

        elif ID =='pull_results' and times_pressing_pull_results > 0:
            button = os.path.abspath(self._buttons['pull_results'])
            while times_pressing_pull_results > 0:
                self._press_button(button, dur_mov, loading_sec)
                times_pressing_pull_results -= 1
            return

        else:
            button = os.path.abspath(self._buttons[ID])
            self._press_button(button, dur_mov, loading_sec)
            return self


     #################################################   
        
    ####### ALTERAR ESTA FUNÇÃO USANDO PYAUTOGUI.PYXEL
    def __get_color_status(self, img):
        """
        Dado um pixel determina o status de sua cor.
        Importa variáveis de kdspy_buttons.py.

        'popularity':
            red    -> low    -> bad    -> -1
            yellow -> medium -> medium ->  0
            green  -> high   -> good   -> +1

        'potential':
            red    -> low    -> bad    -> -1
            yellow -> medium -> medium ->  0
            green  -> high   -> good   -> +1

        'competition':
            red    -> high   -> bad    -> -1
            yellow -> medium -> medium ->  0
            green  -> low    -> good   -> +1

        Args:
        -----
        img: PIL.Image.Image
            formato imagem

        Returns:
        -------
            'bad' ou 'medium' ou 'good': str
        """
        red_pixel    = Image.open(self._red_signal).getpixel(self._pixel_coord)
        yellow_pixel = Image.open(self._yellow_signal).getpixel(self._pixel_coord)
        green_pixel  = Image.open(self._green_signal).getpixel(self._pixel_coord)
        test_pixel   = img.getpixel(self._pixel_coord)

        if test_pixel == red_pixel:
            return '-1'
        elif test_pixel == yellow_pixel:
            return '0'
        elif test_pixel == green_pixel:
            return '1'
        else:
            raise Exception("cor inválida, verificar.")


    def _get_suffix(self):
        """
        Retorna um texto contendo a classificação dos atributos:
        'popularity', 'potential' e 'competition' que será
        usado como sufixo do nome do arquivo .csv.

        OBS: chama a função _get_color_status(imagem)
        ----
        Returns:
        --------
        suffix: str
            texto que será incorporado no final do nome do
            arquivo.
        """
        list_attr = [
        # explicação de como funciona as coordenadas da imagem:
        # bottom-left, top-right, width, height
        # bottom-left, top-right = diagonal /
        # width, height = 19 x 19 px  -> width = ---  height |
        # left, top, width, height = (left, top, width, height)
            ( 'popularity', (1033, 630, 19, 19)),
            ( 'potential',  (1083, 630, 19, 19)),
            ( 'competition',(1133, 630, 19, 19)),
        ]

        suffix = ''
        for attribute, coord in list_attr:
            imagem = pyautogui.screenshot(region = coord)
            status_text = self.__get_color_status(imagem)
            suffix = suffix + f"{attribute}#{status_text}#"

        return suffix


    def _open_and_pull_results(self, sleep, pulls):
        """
        Apre a extensão KDSpy, aguarda até carregar e
        aperta o botão 'Pull Results' (4x)
        """
        self.action(ID='open', loading_sec=7)
        self.action(ID='pull_results', times_pressing_pull_results=pulls)
        # esperar 49-51 segundos para careregar 100 dados
        time.sleep(sleep)
        return


    def _press_export_and_del_name(self):
        """
        Aperta o botão 'export' e ao abrir a janela de diálogo de
        salvar arquivo, vai com o mouse no começo da caixa para
        deletar o atual nome do .csv.
        """
        self.action(ID='export')
        time.sleep(5.)
        # move até o início da caixa para inserir o nome do arquivo
        # (137,626) = (x,y) coord do início da caixa
        pyautogui.moveTo((137,626), duration = 0.5)
        pyautogui.click()
        pyautogui.press('del', presses=75)
        return


    def _rename_save_close(self, keyword, date, suffix):
        """
        Renomeia o arquivo, aperta o botão 'salvar' e
        fecha a extensão KDSpy.

        Args:
        -----
        keyword: str
            nome da keyword

        date: str
            string obtida da data do dia

        suffix: str
            obtido através da função _get_suffix()
        """
        file_name = f"{date}_{keyword}_#{suffix}"

        pyautogui.typewrite(file_name, interval=0.05)
        time.sleep(2.)
        # coordenada do botao salvar
        pyautogui.moveTo((1196,696), duration = 0.5)
        pyautogui.click()
        self.action(ID='close')
        return


    def actions_on_kdspy(self, keyword, date, sec_loading=50, pulls=4):
        """
        Performa uma ação completa na extensão KDSpy

        Args:
        -----
        keyword: str
            nome da keyword

        date: str
            string obtida da data de hoje

        sec_loading: int
            Segundos esperando por carregar resultados.
            Default = 50

        pulls: int
            Número de vezes em que se aperta o botão 'Pull Results'
            Default = 4
        """
        # sleep=50, pulls=4
        self._open_and_pull_results(sleep=sec_loading, pulls=pulls)
        #
        suf = self._get_suffix()
        #
        self._press_export_and_del_name()
        #
        self._rename_save_close(keyword=keyword, date=date, suffix=suf)
        return
