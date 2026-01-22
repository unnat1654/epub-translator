import os
import sys
from epub_translator import LANGUAGES, TranslatorEngine

DEFAULT_LANG = "en"


def print_banner():
    print(r"""
                          _           _                       _       _
                         | |         | |                     | |     | |
          ___ _ __  _   _| |__ ______| |_ _ __ __ _ _ __  ___| | __ _| |_ ___  _ __
         / _ \ '_ \| | | | '_ \______| __| '__/ _` | '_ \/ __| |/ _` | __/ _ \| '__|
        |  __/ |_) | |_| | |_) |     | |_| | | (_| | | | \__ \ | (_| | || (_) | |
         \___| .__/ \__,_|_.__/       \__|_|  \__,_|_| |_|___/_|\__,_|\__\___/|_|
             | |
             |_|
""")
    print("=" * 90)
    print("     A tool for translating epub files to different languages")
    print(" using the Google Translate, with support for custom dictionaries.")
    print("=" * 90)


def prompt_epub_path():
    while True:
        raw = input('? Enter epub file path or drag and drop (type "e" to exit): ').strip()

        if raw.lower() == "e":
            sys.exit(0)

        # handle drag & drop quotes
        path = raw.strip().strip('"').strip("'")

        if os.path.isfile(path) and path.lower().endswith(".epub"):
            return os.path.abspath(path)

        sys.exit()


def prompt_language():
    raw = input(f'? Enter destination language (Default: {DEFAULT_LANG}): ').strip()
    if raw and raw not in LANGUAGES.keys():
        print("❌ Invalid Language.")
        sys.exit()
    return raw if raw else DEFAULT_LANG


def prompt_dictionary():
    raw = input('? Enter translation dictionary file path or drag and drop (Default: empty): ').strip()

    if not raw:
        return None

    path = raw.strip().strip('"').strip("'")

    if os.path.isfile(path):
        return os.path.abspath(path)

    print("⚠ Dictionary file not found. Ignoring.")
    return None


if __name__ == '__main__':
    print_banner()

    epub_path = prompt_epub_path()
    lang = prompt_language()
    dict_path = prompt_dictionary()

    
    engine=TranslatorEngine()

    if dict_path:
        engine.translation_dict_file_path= dict_path
        if not engine.get_translation_dict_contents():
            sys.exit()
    engine.dest_lang = lang
    
    engine.start(epub_path)
    


