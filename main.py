import json
import logging
import argparse

from string import Template
from cli_decorator.Palette import *
from cli_decorator.Logger import *

class StaticCheck:
    LEVEL = {logging.INFO:"info", logging.WARNING:"warning", logging.ERROR:"error"}
    COLOR = {logging.INFO:COLOR.GREEN, logging.WARNING:COLOR.YELLOW, logging.ERROR:COLOR.RED}
    LEVEL_FROM_ID = {"DI":logging.INFO, "DW":logging.WARNING, "DE":logging.ERROR}

    def __init__(self, **kargs):
        self.id_ = self.__class__.__name__
        try:
            self.level_ = self.LEVEL_FROM_ID[self.id_[:2]]
        except:
            print("ALL CHECK NAMES SHALL START WITH DI(info), DW(warning) or DE(ERROR)")
        self.template_ = self.MSG_TEMPLATE 
        self.kargs_ = kargs
        self.description_ = self.__class__.__doc__

    def id(self):
        return self.id_

    def tax(self):
        return self.TAX

    def cl(self, text, color, palette=DefaultPalette, enable_color=True):
        if enable_color:
            return reset(rgb(text, palette()[color]))
        return text

    def emit(self, logger, enable_color=True):
        message = f"[{self.cl(self.TAX, COLOR.BLUE, enable_color=enable_color)}][{self.cl(self.id_, self.COLOR[self.level_], enable_color=enable_color)}] {self.msg()}"
        eval(f"logger.{self.LEVEL[self.level_]}(message)")

    def msg(self):
        return self.template_.safe_substitute(self.kargs_)

    def level(self):
        return self.level_

    def description(self):
        return self.description_

class DE0100(StaticCheck):
    """this checks things"""
    TAX = "DOXY"
    MSG_TEMPLATE = Template("$msg")

class DW0101(StaticCheck):
    TAX = "DOXY"
    MSG_TEMPLATE = Template("$file doxy error")

class DI0102(StaticCheck):
    TAX = "LLDAC"
    MSG_TEMPLATE = Template("$source != $diagram $msg")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="log text")
    parser.add_argument(
        '-l', '--log_level',
        default='debug', choices=['error', 'warning', 'info', 'debug', 'verbose'],
        help="app log level")
    args = parser.parse_args()

    logger = StaticAnalysisLogger(logging.INFO)
    logger.emit(DE0100(msg="missing documentation on function blabla"))
    logger.emit(DW0101(file="include/header.h:35"))
    logger.emit(DW0101(file="include/header.h:35"))
    logger.emit(DI0102(source="include/header.h", diagram="CL_header.h", msg="fuction blabla does not match"))
    logger.emit(DW0101(file="include/header.h:35"))
    logger.emit(DW0101(file="include/header.h:35"))

    print(json.dumps(logger.report(), indent=2))
