# Python 3.8
"""
DISCLAIMER:
# from https://realpython.com/python-logging/
===============================================================================================
> Logger: This is the class whose objects will be used in the application code directly to
call the functions.
===============================================================================================
> LogRecord: Loggers automatically create LogRecord objects that have all the information
related to the event being logged, like the name of the logger, the function, the line
number, the message, and more.
===============================================================================================
> Handler: Handlers send the LogRecord to the required output destination, like the console
or a file. Handler is a base for subclasses like StreamHandler, FileHandler, SMTPHandler,
HTTPHandler, and more. These subclasses send the logging outputs to corresponding destinations,
like sys.stdout or a disk file.
===============================================================================================
> Formatter: This is where you specify the format of the output by specifying a string format
that lists out the attributes that the output should contain.
===============================================================================================
mais informações:
https://www.golinuxcloud.com/python-logging/#Python_Logging_Levels

"""
import os
import logging


LINEG = '=' * 135
LINE = '-' * 135
HEADER_LOG = "%(asctime)s| Module: %(name)s| %(levelname)s| Function: %(funcName)s"
MESSAGE_LOG = "%(message)s"
ERROR_MESSAGE_STRUCTURE = f"{LINEG}\n{HEADER_LOG}\n{LINE}\n{MESSAGE_LOG}"


# classe inspirada no exemplo do site mencionado acima
class Log:
    """Cria e armazena logs/mensagens para debugar"""

    def __init__(self, module_name):
        self.log_file_path = os.path.abspath(".\\logs\\errors.log")
        
        # Create a custom logger
        self.logger = logging.getLogger(module_name)
        
        # Create handlers:
        # toda vez que usar a classe vai aparecer uma mensagem na tela 
        # (console) e vai gravar no arquivo.
        # c -> stream (aparece no console)
        # f -> file   (fica gravado em um arquivo)
        self.c_handler = logging.StreamHandler()
        self.f_handler = logging.FileHandler(self.log_file_path, 'a')
        
        # Create formatters
        self.c_format = logging.Formatter(ERROR_MESSAGE_STRUCTURE)
            #'%(name)s| %(levelname)s| %(message)s')
        self.f_format = logging.Formatter(ERROR_MESSAGE_STRUCTURE)
        
        # adding levels to handlers
        self.c_handler.setLevel(logging.CRITICAL)
        self.f_handler.setLevel(logging.ERROR)
        
        # adding formatters to handlers
        self.c_handler.setFormatter(self.c_format)
        self.f_handler.setFormatter(self.f_format)
        
        # Add handlers to the logger
        self.logger.addHandler(self.c_handler)
        self.logger.addHandler(self.f_handler)

    def add_error_message(self, text):
        
        HEADER_LOG = """
==================================================================================================================================
|%(asctime)26s|%(name)33s| %(levelname)17s|Method: %(funcName)43s             |
%(message)s
"""        

        
        """  
==================================================================================================================================
|2021-04-15 11:25:11,652 | Module: kdspy_analytics-ERRORS  | ERROR           | Method: _get_total_bullshit_tohguether_like_a_()  |
"""

        

        
        %(message)s        
        """
        
        
        MESSAGE_LOG = "%(message)s"
        ERROR_MESSAGE_STRUCTURE = f"{LINEG}\n{HEADER_LOG}\n{LINE}\n{MESSAGE_LOG}"
        
        
        """acrescenta mensagem de erro"""
        self.message = f"{text}\n{LINE}\n"
        return self.message

