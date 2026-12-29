"""Tests for the package's version."""

import importlib
import importlib.metadata

import hca_smart_sync


def test_version_fallback_matches_the_installed_version(monkeypatch):
    installed = importlib.metadata.version("hca-smart-sync")

    def metadata_missing(name):
        raise importlib.metadata.PackageNotFoundError(name)

    with monkeypatch.context() as patched:
        patched.setattr(importlib.metadata, "version", metadata_missing)
        fallback = importlib.reload(hca_smart_sync).__version__
    importlib.reload(hca_smart_sync)

    assert fallback == installed
