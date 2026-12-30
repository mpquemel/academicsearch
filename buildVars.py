# -*- coding: UTF-8 -*-
"""Build customizations for the academicsearch NVDA add-on (AddonTemplate layout)."""

from site_scons.site_tools.NVDATool.typings import AddonInfo, BrailleTables, SymbolDictionaries, SpeechDictionaries
from site_scons.site_tools.NVDATool.utils import _

addon_info = AddonInfo(
    addon_name="academicsearch",
    addon_summary=_('Academic Search Explorer'),
    addon_description=_('Facilitates academic, legal, and scientific research by directing search terms to parameterized services in the default browser.'),
    addon_version="1.0.0",
    addon_changelog=_('1.0.0:\n- Fixed i18n, modal handling and URL templates.\n- Initial public release of Academic Search Explorer.'),
    addon_author="Melhym Quemel <mpquemel@gmail.com>",
    addon_url="https://github.com/mpquemel/academicsearch",
    addon_sourceURL="https://github.com/mpquemel/academicsearch",
    addon_docFileName="readme.html",
    addon_minimumNVDAVersion="2026.1.0",
    addon_lastTestedNVDAVersion="2026.3.3",
    addon_updateChannel=None,
    addon_license="GPL 2",
    addon_licenseURL="https://www.gnu.org/licenses/gpl-2.0.html",
)

pythonSources: list[str] = [
    "addon/globalPlugins/academicSearch/*.py",
]

i18nSources: list[str] = pythonSources + ["buildVars.py"]

excludedFiles: list[str] = [
    "**/__pycache__/*",
    "**/*.pyc",
    "**/*.pyo",
    "**/*.pot",
    "**/*.tmp",
    "**/.DS_Store",
]

baseLanguage: str = "en"

markdownExtensions: list[str] = [
    "markdown.extensions.tables",
    "markdown.extensions.toc",
    "markdown.extensions.nl2br",
    "markdown.extensions.extra",
]

brailleTables: BrailleTables = {}
symbolDictionaries: SymbolDictionaries = {}
speechDictionaries: SpeechDictionaries = {}
