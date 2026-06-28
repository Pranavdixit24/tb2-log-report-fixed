"""
Verifier for dynamo/log-report.

Expected values for the bundled access.log (6 lines, 3 unique IPs):
  total_requests = 6
  unique_ips     = 3
  top_path       = "/index.html"
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load_report():
    """Parse /app/report.json; fail fast with a clear message if missing or invalid."""
    assert REPORT.exists(), "/app/report.json does not exist"
    try:
        data = json.loads(REPORT.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError(f"/app/report.json is not valid JSON: {exc}") from exc
    assert isinstance(data, dict), "/app/report.json must be a JSON object, not a list or scalar"
    return data


def test_total_requests():
    """Criterion 1: total_requests is the integer count of all log lines (expected: 6)."""
    data = _load_report()
    assert "total_requests" in data, "report.json is missing the key 'total_requests'"
    assert data["total_requests"] == 6, (
        f"total_requests should be 6, got {data['total_requests']!r}"
    )


def test_unique_ips():
    """Criterion 2: unique_ips is the integer count of distinct client IPs (expected: 3)."""
    data = _load_report()
    assert "unique_ips" in data, "report.json is missing the key 'unique_ips'"
    assert data["unique_ips"] == 3, (
        f"unique_ips should be 3, got {data['unique_ips']!r}"
    )


def test_top_path():
    """Criterion 3: top_path is the URL path with the most requests (expected: '/index.html')."""
    data = _load_report()
    assert "top_path" in data, "report.json is missing the key 'top_path'"
    assert data["top_path"] == "/index.html", (
        f"top_path should be '/index.html', got {data['top_path']!r}"
    )
