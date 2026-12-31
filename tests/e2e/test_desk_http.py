"""Run against a live desk: `make lab-up && make test-e2e` (or set E2E_URL)."""

import os
import urllib.request

import pytest

URL = os.environ.get("E2E_URL")
pytestmark = pytest.mark.skipif(not URL, reason="set E2E_URL to a running desk")


def get(path, token=None):
    request = urllib.request.Request(f"{URL}{path}")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    return urllib.request.urlopen(request, timeout=5)


def test_regions_see_their_own_citation():
    assert b"N-7" in get("/tickets/101", "north-demo").read()
    assert b"S-2" in get("/tickets/101", "south-demo").read()


def test_ready():
    assert get("/ready").status == 200
