#!/usr/bin/env python3

import logging
from pathlib import Path

from babel.messages.mofile import write_mo
from babel.messages.pofile import read_po
from setuptools import setup
from setuptools.command.build import build


class buildex(build):
    def run(self):
        directory = Path("src/i18n")
        locale = "ja"
        domain = "messages"
        input_file = directory / locale / "LC_MESSAGES" / f"{domain}.po"

        po_files = []
        mo_files = []

        po_files.append((locale, input_file))
        mo_files.append(directory / locale / "LC_MESSAGES" / f"{domain}.mo")

        for idx, (locale, po_file) in enumerate(po_files):
            mo_file = mo_files[idx]
            infile = Path.open(po_file)
            try:
                catalog = read_po(infile, locale)
            finally:
                infile.close()

            if catalog.fuzzy:
                logging.warning("catalog %r is marked as fuzzy, skipping", po_file)
                continue

            for message, errors in catalog.check():
                for error in errors:
                    logging.error("error: %s:%d: %s", po_file, message.lineno, error)

            logging.info("compiling catalog %r to %r", po_file, mo_file)

            outfile = Path.open(mo_file, "wb")
            try:
                write_mo(outfile, catalog)
            finally:
                outfile.close()

        build.run(self)


setup(
    cmdclass={
        "build": buildex,
    },
)
