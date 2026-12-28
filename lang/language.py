from abc import abstractmethod


class Language:
    def __init__(self) -> None:
        pass

    @abstractmethod
    def getCompileCommand(self, filename: str) -> list[str] | None:
        pass

    @abstractmethod
    def getCommand(self, filename: str) -> list[str]:
        pass
