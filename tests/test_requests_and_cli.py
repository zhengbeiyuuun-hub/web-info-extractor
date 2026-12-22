import sys
from unittest.mock import Mock

import pytest
import requests

from web_info_extractor import main
from web_info_extractor.extractor import WebInfoExtractor

URL = "https://start.test/"


@pytest.fixture
def get(monkeypatch):
    response = Mock(spec=requests.Response, url=URL, content=b"")
    mock_get = Mock(return_value=response)
    monkeypatch.setattr(requests, "get", mock_get)
    return mock_get


def test_timeout_status_and_redirect_base(get):
    response = get.return_value
    response.url = "https://final.test/docs/index.html"
    response.content = b'<title>Guide</title><a href="next">Next</a>'

    page = WebInfoExtractor(timeout=2.5).extract(URL)

    get.assert_called_once_with(URL, timeout=2.5)
    response.raise_for_status.assert_called_once_with()
    assert page.title == "Guide"
    assert page.links == ["https://final.test/docs/next"]
    assert page.count == 1


@pytest.mark.parametrize(
    "error",
    [
        requests.HTTPError("404 Not Found"),
        requests.ConnectionError("Connection refused"),
        requests.Timeout("Read timed out"),
    ],
)
def test_request_error_includes_url_and_preserves_cause(get, error):
    if isinstance(error, requests.HTTPError):
        get.return_value.raise_for_status.side_effect = error
    else:
        get.side_effect = error

    with pytest.raises(RuntimeError) as caught:
        WebInfoExtractor().extract(URL)

    assert caught.value.__cause__ is error
    assert URL in str(caught.value)
    assert str(error) in str(caught.value)


def test_cli_prints_each_unique_link_on_its_own_line(get, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["web-info-extractor", URL])
    get.return_value.content = b"""
        <title>Home</title>
        <a href="/z">Z</a><a href="/a">A</a><a href="/z">Z</a>
    """
    main()

    get.assert_called_once_with(URL, timeout=10)
    output = capsys.readouterr()
    assert output.err == ""
    assert output.out.splitlines() == [
        "标题: Home",
        "链接数量: 2",
        "https://start.test/z",
        "https://start.test/a",
    ]


def test_cli_failure_exits_with_stderr_only(get, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["web-info-extractor", URL])
    get.side_effect = requests.Timeout("Read timed out")

    with pytest.raises(SystemExit) as caught:
        main()

    assert caught.value.code == 1
    output = capsys.readouterr()
    assert output.out == ""
    assert output.err == f"网页请求失败（{URL}）：Read timed out\n"
