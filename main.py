import argparse

from app import App
from lang.language import Language
from lang.python import Python
from lang.whoami import Whoami


def main():
    languages: dict[str, Language] = {
        "python": Python(),
        "whoami": Whoami(),
    }
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", required=True, choices=languages.keys())
    parser.add_argument("--filename", required=True)
    parser.add_argument("--source", required=True)
    args = parser.parse_args()

    app = App(
        language=languages[args.language],
        filename=args.filename,
        source=args.source,
    )
    app.run()


if __name__ == "__main__":
    main()
