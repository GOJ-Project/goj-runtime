import base64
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
        source: str,
    ):
        self.language = language
        self.filename = filename
        self.source = source

    def _write_program(self) -> None:
        converted = base64.b64decode(self.source)

        with open(self.filename, "wb") as f:
            f.write(converted)

    def _compile_program(self) -> None:
        compile_command = self.language.getCompileCommand(self.filename)
        if compile_command:
            process = subprocess.Popen(
                compile_command, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL
            )

            status = process.wait()

            # TODO: better error handling
            if status != 0:
                raise Exception("Failed to compile program")

    def _profile_and_run(self) -> None:
        command = self.language.getCommand(self.filename)
        process = subprocess.Popen(command)

        pid, status, rusage = os.wait4(process.pid, 0)

        memory_usage_mb = convert_rusage_maxrss_mb(rusage.ru_maxrss)

        # TODO: HACK: Here, a newline is printed right before just in case the program does not
        # terminate in a newline. Since the goj-grader strips trailing/leading whitespace
        # with .strip(), it shouldn't be too much of an issue to introduce an extra newline
        # in the case that the program DOES terminate with a newline. A better solution
        # should probably be implemented.
        print(f"\n{memory_usage_mb}")

        sys.exit(os.waitstatus_to_exitcode(status))

    def run(self) -> None:
        self._write_program()

        self._compile_program()

        self._profile_and_run()
