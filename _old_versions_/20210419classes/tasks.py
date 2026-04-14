import os
import time
import numpy as np
import pandas as pd
import pyautogui
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from PIL import Image


pyautogui.FAILSAFE = True


class Tasks:
    """Tarefas a fazer dentro do site."""
    def __init__(self, driver, element, cat, kdspy):
        self.driver   = driver
        self.element  = element
        self.cat      = cat
        self.kdspy    = kdspy
        self.date     = datetime.strftime(datetime.today(), "%Y-%m-%d")
        self.main_url = (r"https://s3-us-west-2.amazonaws.com/kindlespy"
                         r"/kindlestore.html")


    def open_browser(self, sleep = 2):
        """
        Entra no site da amazon, fechando a janela pop-up da extensão kdspy.

        Params.
        --------
        sleep: float
            Segundos que a função vai ficar parada.
            Default = 2s
        """
        # verifica se há duas abas abertas (pop up do kdspy)
        try:
            main_window = self.driver.window_handles[0]
            pop_up      = self.driver.window_handles[-1]
            #fecha 2nd aba
            self.driver.switch_to.window(pop_up)
            self.driver.close()
            # muda p/ 1st aba
            self.driver.switch_to.window(main_window)

        except:
            pass

        finally:
            time.sleep(sleep)
            self.driver.get(self.main_url)
        return self


    def set_usa_address(self):
        """Muda o endereço para zip code 19149 nos USA."""
        #Ativando cada passo do método:
        self.element.press_local()
        time.sleep(1.5)
        self.element.filling_zip()
        time.sleep(0.5)
        self.element.press_apply()
        time.sleep(4.)
        self.element.press_continue()
        return self


    def search_for_keyword(self, keyword, sleep):
        """Procura por uma keyword/kw phrase"""
        time.sleep(sleep/2)
        self.element.insert_keyword_textbox(keyword)
        time.sleep(sleep)
        self.element.press_submit_search()
        return self


    def get_best_sellers_csv(self, categories = []):
        """
        Performa uma ação completa de exportar .csv de uma
        determinada keyword ou de uma lista de keywords.

        Args:
        -----
        categories: array like
            'lista' contendo várias best seller keywords.
        """
        if not categories:
            categories = self.cat.best_sellers[2:]

        for keyword in categories:
            routes = self.cat.find_route(keyword)

            for xpath in routes:
                # ->move até o elemento
                self.element.press_best_seller_category(xpath)
                time.sleep(2.)

                if len(routes)==1:
                    self.kdspy.actions_on_kdspy(keyword=keyword, date=self.date)
                    break
                #se é penultimo -> é este que deve pegar os dados
                elif xpath == routes[-2]: #se é penultimo
                    self.kdspy.actions_on_kdspy(keyword=keyword, date=self.date)
                else:
                    pass
        return
    
    
    def extract_data(self, keyword, search_interval = 0.7)
