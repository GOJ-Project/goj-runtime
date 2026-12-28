from lang.language import Language


class Whoami(Language):
    def getCompileCommand(self, filename: str) -> list[str] | None:
        return None

    def getCommand(self, filename: str) -> list[str]:
        return ["whoami"]
