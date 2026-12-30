"""Headless tests for the academicSearch NVDA add-on."""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
sys.path.insert(0, str(ADDON_DIR / "globalPlugins"))


def test_import_addon():
    import academicSearch  # noqa: F401

    assert hasattr(academicSearch, "GlobalPlugin")


def test_plugin_instantiates():
    from academicSearch import GlobalPlugin

    gp = GlobalPlugin()
    assert gp is not None
    gp.terminate()


def test_services_db_has_all_services():
    from academicSearch import GlobalPlugin

    gp = GlobalPlugin()
    cats = gp.search_data.get("categories", [])
    assert len(cats) == 6, len(cats)
    total = sum(len(c.get("services", [])) for c in cats)
    assert total == 55, total


def test_every_service_has_url_template():
    from academicSearch import GlobalPlugin

    gp = GlobalPlugin()
    missing = []
    for cat in gp.search_data.get("categories", []):
        for srv in cat.get("services", []):
            if not srv.get("url_template"):
                missing.append(srv.get("id"))
    assert not missing, missing


def test_docs_exist_for_all_locales():
    doc_dir = ADDON_DIR / "doc"
    langs = [d.name for d in doc_dir.iterdir() if d.is_dir()]
    assert len(langs) == 17, langs
    for lang in langs:
        assert (doc_dir / lang / "readme.md").is_file(), lang
        assert (doc_dir / lang / "readme.html").is_file(), lang


def test_locales_have_po_mo_and_manifest():
    loc_dir = ADDON_DIR / "locale"
    langs = [d.name for d in loc_dir.iterdir() if d.is_dir()]
    assert len(langs) == 17, langs
    for lang in langs:
        base = loc_dir / lang
        assert (base / "LC_MESSAGES" / "nvda.po").is_file(), lang
        assert (base / "LC_MESSAGES" / "nvda.mo").is_file(), lang
        assert (base / "manifest.ini").is_file(), lang
