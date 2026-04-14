import numpy as np
import pandas as pd


class Bscategories:
    """xpaths das best sellers por categorias"""
    def __init__(self):
        self._pickle      = '.\\tables\\best_sellers.pickle'
        self.table        = pd.read_pickle(self._pickle)
        self.best_sellers = self.table.bs_keywords.to_list()


    def find_xpath(self, text = [], beggining=False, back_cat=False):
        """Retorna de o xpath uma keyword.
        Args:
        -----
        text: str
            Nome da keyword
            Default [] -> vazio
        beggining: bool
            Se True, retorna o xpath da categoria mais acima
            chamada 'Kindle eBooks' (layer 0)
        back_cat: bool
            Se True, retorna o xpath da categoria layer 1

        Returns:
        --------
        xpath: str
        """
        def _find_xpath(self, _text):
            """helper function"""
            _condition = (self.table['bs_keywords'] == _text)
            _xpath = self.table.loc[_condition, 'xpath'].values[0]
            return _xpath

        if not text:

            if beggining and not back_cat:
                text = "Kindle eBooks"
                return _find_xpath(self, text)

            elif beggining and back_cat:
                raise Exception("condições 'beggining' e 'back_cat' não podem ser ativadas ao mesmo tempo.")

            elif not beggining and back_cat:
                text = "_back_to_category"
                return _find_xpath(self, text)
            else:
                raise Exception("por favor, providencie uma keyword válida.")
        else:
            try:
                return _find_xpath(self, text)
            except:
                raise Exception("por favor, providencie uma keyword válida.")


    def find_route(self, keyword):
        """
        Retorna a rota de uma keyword.
        Args:
        -----
        keyword: str
            Nome da keyword

        Returns:
        --------
        route: list
        """
        condition = (self.table.bs_keywords == keyword)
        route = self.table.loc[condition, 'route'].values[0]
        return route


    def _generate_route(self, keyword):
        """
        Retorna uma lista com a rota de xpaths de uma best seller keyword.
        É utilizada para atualizar um dataframe.

        Args:
        ----
        keyword: str
            nome da keyword/keyword phrase

        Returns:
        -------
        route: list
            lista com a rota de xpaths
        """
        _parent = lambda x: self.table.loc[(self.table['bs_keywords']==x), 'parent'].values[0]
        _layer  = lambda x: self.table.loc[(self.table['bs_keywords']==x),  'layer'].values[0]
        _xpath  = lambda x: self.table.loc[(self.table['bs_keywords']==x),  'xpath'].values[0]

        xpath_groups  = list(" ")
        current_layer = _layer(keyword)

        if current_layer == 0:
            lst_ = list()
            return lst_

        else:

            while current_layer >= 1:
                xp = _xpath(keyword)

                if current_layer == 1:
                    xpath_groups[0] = xp
                    break
                else:
                    xpath_groups.append(xp)
                    keyword = _parent(keyword)
                    current_layer -=1

        route = list(reversed(xpath_groups))
        return route


    def update_best_seller_table(self):
        """
        Gera uma planilha excel e um doc .pickle com a coluna 'route'
        atualizada.
        """
        self.table['route'] = self.table.loc[:,'bs_keywords']\
                              .apply(lambda k: self._generate_route(k))
        self.table.to_excel('..\\tables\\best_seller_route_up.xlsx', index=False)
        self.table.to_pickle('..\\tables\\best_seller_route_up.pickle')
        return self.table
