import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# Backend/__init__.py builds Database() at import time and needs 2 URIs. Motor connects lazily, so fake ones are safe.
os.environ.setdefault("DATABASE", "mongodb://localhost/a,mongodb://localhost/b")


#----- Keep the thumbnail disk cache inside pytest's temp folder
@pytest.fixture(autouse=True)
def _thumb_cache_dir(tmp_path, monkeypatch):
    from Backend.helper import thumb_cache
    monkeypatch.setattr(thumb_cache, "_CACHE_DIR", str(tmp_path / "thumbs"))
    yield
