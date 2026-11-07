import gettext
from pathlib import Path

dirpath = Path(__file__).parent
i18n = dirpath / "i18n"

translation = gettext.translation("messages", i18n, languages=["ja"], fallback=True)
_ = translation.gettext

print(_("Hello World!"))
