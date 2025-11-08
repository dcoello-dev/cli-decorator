import logging
import datetime
from collections import defaultdict

from cli_decorator.Palette import *

C_DIS = dict(VERBOSE=COLOR.GREY, DEBUG=COLOR.GREY, INFO=COLOR.GREEN,
                WARNING=COLOR.YELLOW, ERROR=COLOR.RED, ONGOING=COLOR.YELLOW)

class ColorHandler(logging.Handler):

    def __init__(self, context="Main", enable_color=True):
        super().__init__()
        self.context_ = context
        self.enable_color_ = enable_color

    def cl(self, text, color, palette=DefaultPalette):
        if self.enable_color_:
            return reset(rgb(text, palette()[color]))
        return text

    def emit(self, record):
        print(self.get_msg(record.levelname, record.getMessage()))

    def get_msg(self, level_log, msg):
        level = "%(level)-7s" % {"level": level_log}
        return f"[{datetime.datetime.now().time()}] [{self.cl(self.context_, COLOR.BLUE)}] [{self.cl(level, C_DIS[level_log])}]: {msg}"

# class IStaticCheck:


class StaticAnalysisHandler(ColorHandler):
    SIMBOL = dict(VERBOSE="->", DEBUG="->", INFO="+", WARNING="~", ERROR="x", ONGOING="->")
    def __init__(self,context="Main", enable_color=True):
        super().__init__(context, enable_color)

    def get_msg(self, level_log, msg):
        return f"{self.cl(self.SIMBOL[level_log], C_DIS[level_log])} {msg}"

class StaticAnalysisLogger:

    _INSTANCE = None

    def __new__(cls, *args, **kwargs):
        if cls._INSTANCE is None:
            cls._INSTANCE = super(StaticAnalysisLogger, cls).__new__(cls)
        return cls._INSTANCE

    def __init__(self, log_level, enable_color=True):
        self.enable_color_ = enable_color
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(log_level)
        self.logger.addHandler(StaticAnalysisHandler(enable_color=enable_color))
        self.report_ = defaultdict(lambda: defaultdict(int))

    def color_enabled(self) -> bool:
        return self.enable_color_

    def emit(self, check):
        check.emit(self.logger, enable_color=self.enable_color_)
        self.report_[check.tax()][check.id()] += 1

    def report(self):
        return self.report_







