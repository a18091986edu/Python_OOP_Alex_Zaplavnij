from abc import ABC, abstractmethod
from datetime import datetime


class Handler(ABC):
    @abstractmethod
    def emit(self, message: str):
        pass


class ConsoleHandler(Handler):
    def emit(self, message: str):
        print(message)


class FileHandler(Handler):
    def emit(self, message: str):
        return f"Запись в файл: {message}"


class TimeMixin:
    def format_with_timestamp(self, message: str):
        return f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}][{message}]"


class Logger(TimeMixin):
    def __init__(self, handlers: list[Handler]):
        self._handlers = handlers

    def log(self, message: str):
        formatted_message = self.format_with_timestamp(message)
        for handler in self._handlers:
            handler.emit(formatted_message)

    def __call__(self, message: str):
        self.log(message)
