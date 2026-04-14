from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains


class Elements:
    """Pequenas ações a serem executadas em elementos
    específicos no site, como localização, movimentação,
    cliques, digitação, etc..
    """
    def __init__(self, driver):
        self.driver   = driver
        self.zip_code = "19149"


    def print_status(self, WebElement):
        """
        Printa vários status de um WebElement.

        Args:
        -----
        WebElement: selenium.WebElement
        """
        #teste de funcionamento de botões
        print("--" * 35                                                        )
        print('attribute class: ', WebElement.get_attribute('class')           )
        print('is_enabled: '     , WebElement.is_enabled()                     )
        print('is_selected: '    , WebElement.is_selected()                    )
        print('is_displayed: '   , WebElement.is_displayed()                   )
        print('loc_scrolled: '   , WebElement.location_once_scrolled_into_view )
        print('location: '       , WebElement.location                         )
        print('parent: '         , WebElement.parent                           )
        print('id: '             , WebElement.id                               )
        print("--" * 35                                                        )
        return


    def _press(self, element, kind = 'xpath', double_click=False):
        """
        Acha um elemento 'clicável' e clica.
        Args.
        -----
        element: str
            nome do elemento.

        kind: str
            tipo de elemento.
            Default = 'xpath'

        double_click: bool
            Se True, dá um clique duplo.
        """
        if kind == 'xpath':
            location = self.driver.find_element_by_xpath(element)
        elif kind == 'id':
            location = self.driver.find_element_by_id(element)
        else:
            raise Exception("providencie um elemento 'xpath' ou 'id'.")

        action = ActionChains(self.driver)
        action.move_to_element(location)
        if double_click == True:
            action.double_click()
        else:
            action.click()
        action.perform()
        return self


    def _fill(self, element, fill_with, kind = 'xpath'):
        """
        Preenche um formulário.

        Args.
        -----
        element: str
            nome do elemento.

        fill_with: str
            texto do que vai digitar.

        kind: str
            tipo de elemento.
            Default = 'xpath'
        """

        if kind == 'xpath':
            location = self.driver.find_element_by_xpath(element)
        elif kind == 'id':
            location = self.driver.find_element_by_id(element)
        else:
            raise Exception("providencie um elemento 'xpath' ou 'id'.")

        location.send_keys(fill_with)
        return self


    def press_local(self):
        """Pressiona o botão de 'local' para mudar o zip-code."""
        deliver_to_button = 'nav-global-location-popover-link'
        self._press(deliver_to_button, kind = 'id')
        return self


    def filling_zip(self):
        """Preenche o espaço em branco com o zip-code."""
        zip_code_box = "//*[@id='GLUXZipUpdateInput']"
        zip_code = self.zip_code
        self._fill(zip_code_box, fill_with = self.zip_code)
        return self


    def press_apply(self):
        """Aperta o botão 'apply'."""
        apply_button = "//*[@id='GLUXZipUpdate']/span/input"
        self._press(apply_button)
        return self


    def press_continue(self):
        """Aperta o botão 'continue'."""
        span_class_button_inner_declarative = "//*[@id='a-popover-3']/div/div[2]/span/span"
        self._press(span_class_button_inner_declarative, double_click=True)
        return self


    def insert_keyword_textbox(self, keyword):
        """
        Insere uma keyword na caixa de procura.
        Uso na tela principal.

        Args.
        -----
        keyword: str
            texto da kayword/keyword phrase.
        """
        search_textbox = "//*[@id='twotabsearchtextbox']"
        self._fill(search_textbox, fill_with = keyword)
        return self


    def press_submit_search(self):
        """Aperta o botão da lupa"""
        search_submit_button = "//*[@id='nav-search-submit-button']"
        self._press(search_submit_button)
        return self


    def press_best_seller_category(self, _xpath):
        """
        Pressiona o botão correspondente ao 'xpath'
        selecionado

        Args:
        -----
        xpath: str
            xpath do elemento correspondente a keyword.

        """
        self._press(element = _xpath)
        return self
