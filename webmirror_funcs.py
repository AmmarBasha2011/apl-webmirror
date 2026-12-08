"""مولّد تلقائياً — مكتبة webmirror لـ APL.

مكتبة webmirror للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webmirror، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBMIRROR_FUNCS = {
    "ويبميرور_ويبميرور_جلب_دومين_اسم": "webmirror.webmirror.get_domain_name",
    "ويبميرور_ويبميرور_مين": "webmirror.webmirror.main",
    "ويبميرور_ويبميرور_ويبسيت_ميرور": "webmirror.webmirror.WebsiteMirror",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_بدء_ميرورينج": "webmirror.webmirror.WebsiteMirror.start_mirroring",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_جلب_لوكال_مسار": "webmirror.webmirror.WebsiteMirror.get_local_path",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_دونلود_ريساورك": "webmirror.webmirror.WebsiteMirror.download_resource",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_ريوريت_لينكس": "webmirror.webmirror.WebsiteMirror.rewrite_links",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_ريوريت_ورل": "webmirror.webmirror.WebsiteMirror.rewrite_url",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_ساف_ريساورك": "webmirror.webmirror.WebsiteMirror.save_resource",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_ميرور_باج": "webmirror.webmirror.WebsiteMirror.mirror_page",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_يكستراكت_لينكس": "webmirror.webmirror.WebsiteMirror.extract_links",
    "ويبميرور_ويبميرور_ويبسيت_ميرور_ينسور_ديريكتوري": "webmirror.webmirror.WebsiteMirror.ensure_directory",
}

WEBMIRROR_CONSTS = {
}

IMPORT_MODULES = ['webmirror', 'webmirror.webmirror']
IMPORT_CHECK = r"(?<![\w.])(?:webmirror)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBMIRROR_HELP = [
    "# webmirror - مكتبة webmirror للغة APL",
]

_WEBMIRROR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _webmirror_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBMIRROR_CONSTS:
        return WEBMIRROR_CONSTS[word]
    if word in WEBMIRROR_FUNCS:
        return WEBMIRROR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBMIRROR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBMIRROR_TOKEN.sub(_webmirror_replace, text)
