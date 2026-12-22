import re
from dataclasses import dataclass
from ipaddress import ip_address
from urllib.parse import urljoin, urlsplit

import requests
from bs4 import BeautifulSoup


@dataclass
class PageInfo:
    title: str
    links: list[str]

    @property
    def count(self) -> int:
        return len(self.links)


def _valid_host(host: str) -> bool:
    if ":" in host or re.fullmatch(r"[0-9.]+", host):
        ip_address(host)  # 无效地址会抛出 ValueError，由链接解析函数处理
        return True

    domain = host.encode("idna").decode("ascii").removesuffix(".")
    return len(domain) <= 253 and all(
        re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label, re.I)
        for label in domain.split(".")
    )


def _absolute_link(base_url: str, href: str) -> str | None:
    if not href:
        return None
    try:
        raw = urlsplit(href)
        if (raw.scheme or href.startswith("//")) and not raw.netloc:
            return None
        url = urljoin(base_url, href)
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            return None
        _ = parts.port  # 访问时校验端口格式和范围
        if _valid_host(parts.hostname):
            return url
    except ValueError:
        return None
    return None


def parse_html(html: str | bytes, base_url: str) -> PageInfo:
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else ""
    links = {}
    for anchor in soup.find_all("a", href=True):
        link = _absolute_link(base_url, anchor["href"].strip())
        if link:
            links[link] = None
    return PageInfo(title, list(links))


class WebInfoExtractor:
    def __init__(self, timeout: float = 10):
        self.timeout = timeout

    def extract(self, url: str) -> PageInfo:
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise RuntimeError(f"网页请求失败（{url}）：{exc}") from exc

        return parse_html(response.content, response.url)
