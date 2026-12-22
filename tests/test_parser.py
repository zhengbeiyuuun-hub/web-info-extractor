import pytest

from web_info_extractor.extractor import parse_html

BASE = "https://site.test/docs/index.html"


def test_title_and_unique_links_in_first_seen_order():
    html = """
        <title>  News &amp; Events  </title>
        <a href=" ../z ">First</a>
        <a href="article">Second</a>
        <a href="https://site.test/z">Duplicate</a>
        <a href="//cdn.test/a">Third</a>
        <a href="/docs/article">Duplicate</a>
    """
    page = parse_html(html, BASE)
    assert page.title == "News & Events"
    assert page.links == [
        "https://site.test/z",
        "https://site.test/docs/article",
        "https://cdn.test/a",
    ]
    assert page.count == 3


@pytest.mark.parametrize(
    "html", ["<p>Hello</p>", "<title></title>", "<title>  </title>"]
)
def test_missing_or_empty_title_without_links(html):
    page = parse_html(html, BASE)
    assert page.title == ""
    assert page.links == []
    assert page.count == 0


def test_no_usable_links():
    html = """
        <a>Missing</a><a href="">Empty</a><a href="   ">Blank</a>
        <a href="mailto:a@site.test">Mail</a>
        <a href="javascript:void(0)">Script</a>
        <a href="ftp://files.test/a">FTP</a>
    """
    page = parse_html(html, BASE)
    assert page.links == []
    assert page.count == 0


@pytest.mark.parametrize(
    "url",
    [
        "https://sub-domain.site.test:65535/a",
        "http://192.0.2.1:8080/",
        "https://[2001:db8::1]:443/",
        "https://例子.测试/",
    ],
)
def test_valid_hosts_and_ports(url):
    page = parse_html(f'<a href="{url}">Link</a>', BASE)
    assert page.links == [url]
    assert page.count == 1


@pytest.mark.parametrize(
    "url",
    [
        "https:///missing",
        "http://:80/",
        "https://bad host.test/",
        "https://-bad.test/",
        "https://bad-.test/",
        "https://bad..test/",
        "http://256.0.0.1/",
        "http://[2001:db8::zz]/",
        "https://site.test:65536/",
        "https://site.test:abc/",
        "https://site.test:-1/",
    ],
)
def test_invalid_address_is_skipped_and_parsing_continues(url):
    html = f'<a href="{url}">Bad</a><a href="/ok">Good</a>'
    page = parse_html(html, BASE)
    assert page.links == ["https://site.test/ok"]
    assert page.count == 1
