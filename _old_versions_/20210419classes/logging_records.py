# Python 3.8
"""
DISCLAIMER:
# from https://realpython.com/python-logging/
https://docs.python.org/3/howto/logging-cookbook.html#logging-cookbook
https://docs.python.org/3/howto/logging.html#arbitrary-object-messages
https://docs.python.org/3/library/logging.handlers.html#logging.FileHandler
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


class BraceMessage:
    def __init__(self, fmt, /, *args, **kwargs):
        self.fmt = fmt
        self.args = args
        self.kwargs = kwargs

    def __str__(self):
        return self.fmt.format(*self.args, **self.kwargs)


class DollarMessage:
    def __init__(self, fmt, /, **kwargs):
        self.fmt = fmt
        self.kwargs = kwargs

    def __str__(self):
        from string import Template
        return Template(self.fmt).substitute(**self.kwargs)
    
    
class Logs:
    """Cria e armazena logs/mensagens para debugar"""
    def __init__(self, infolog_name, errorlog_name, info_file_path='.\\logs\\info.log', error_file_path='.\\logs\\errors_main.log'):
        self.info_log  = logging.getLogger(infolog_name)
        self.info_log.setLevel(logging.DEBUG)
        #
        self.error_log = logging.getLogger(errorlog_name)
        self.error_log.setLevel(logging.DEBUG)
        #
        self.console        = logging.StreamHandler()
        self.console.setLevel(logging.DEBUG)
        #
        self.info_file      = logging.FileHandler(info_file_path, 'a', encoding='utf8')
        self.error_file     = logging.FileHandler(error_file_path, 'a', encoding='utf8')        
        self._set_info_fmt_()
        self._set_error_fmt_()
        self._set_console_fmt_()
        self._set_handlers_()        
    
        
    def _set_info_fmt_(self):
        """info format"""        
        f1 = "--"*130
        f2 = "|%(asctime)s|%(name)s| %(levelname)s|Method: %(funcName)s|%(message)s"
        style = f"{f1}\n{f2}"
        formatter = logging.Formatter(style)       
        self.info_file.setFormatter(formatter)
        return 
    
    
    def _set_error_fmt_(self):
        """error format"""        
        f1 = "=="*130
        f2 = "|%(asctime)26s|%(name)33s| %(levelname)17s|Method: %(funcName)43s"
        f3 = "--"*130
        f4 = "%(message)s"
        style = f"{f1}\n{f2}\n{f3}\n{f4}"       
        formatter = logging.Formatter(style)     
        self.error_file.setFormatter(formatter)
        return
        
        
    def _set_console_fmt_(self):
        """console format"""        
        #
        style = '[%(asctime)s] %(levelname)-8s %(name)-21s %(message)s'
        formatter = logging.Formatter(style)
        self.console.setFormatter(formatter)
        #
        return
    
    
    def _set_handlers_(self):
        """setting handlers"""        
        self.info_log.addHandler(self.console)
        self.info_log.addHandler(self.info_file)
        self.error_log.addHandler(self.console)
        self.error_log.addHandler(self.error_file)
        return