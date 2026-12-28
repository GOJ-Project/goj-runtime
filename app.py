import os
import subprocess
import sys

from lang.language import Language


def convert_rusage_maxrss_mb(maxrss: int):
    # Why mac
    if sys.platform == "darwin":
        max_rss_mb = maxrss / (1024 * 1024)  # Bytes -> MiB
    else:
        max_rss_mb = maxrss / 1024  # KiB -> MiB

    return max_rss_mb


class App:
    def __init__(
        self,
        language: Language,
        filename: str,
    ):
        self.language = language
        self.filename = filename

    def _compile_program(self) -> None:
        compile_command = self.language.getCompileCommand(self.filename)
        if compile_command:
            subprocess.Popen(
                compile_command, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL
            )

    def _profile_and_run(self) -> None:
        command = self.language.getCommand(self.filename)
        process = subprocess.Popen(command)

        pid, status, rusage = os.wait4(process.pid, 0)

        memory_usage_mb = convert_rusage_maxrss_mb(rusage.ru_maxrss)

        print(memory_usage_mb)

        exit(status)

    def run(self) -> None:
        # compile the program
        self._compile_program()

        self._profile_and_run()
