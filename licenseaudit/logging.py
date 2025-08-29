from abc import ABC, abstractmethod
from logging import Logger, getLogger
from typing import Union, Callable, Any, Literal


class Levels:
    """Logging levels."""

    CRITICAL: Literal[50] = 50
    ERROR: Literal[40] = 40
    WARNING: Literal[30] = 30
    INFO: Literal[20] = 20
    DEBUG: Literal[10] = 10
    NOTSET: Literal[0] = 0


class WithLoggingABC(ABC):
    """Abstract class providing logging capabilities."""

    @property
    @abstractmethod
    def logger(self) -> Logger:
        """Logger instance to be used to output logs within a class."""
        raise NotImplementedError


class WithLogging(WithLoggingABC):
    """Base class to be used for providing a logger embedded in the class."""

    @property
    def logger(self) -> Logger:
        """
        Create logger.

        :return: default logger
        """
        return getLogger(str(self.__class__).replace("<class '", "").replace("'>", ""))

    def logResult(
        self,
        msg: Union[Callable[..., str], str],
        level: Literal[
            "CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG", "NOTSET"
        ] = "INFO",
    ) -> Callable[..., Any]:
        """
        Return a decorator to allow logging of inputs/outputs.

        :param msg: message to log
        :param level: logging level
        :return: wrapped method
        """

        def wrap(x: Any) -> Any:
            if isinstance(msg, str):
                self.logger.log(getattr(Levels, level), msg)
            else:
                self.logger.log(getattr(Levels, level), msg(x))
            return x

        return wrap
