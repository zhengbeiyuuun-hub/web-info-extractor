import argparse

from .extractor import WebInfoExtractor


def main() -> None:
    parser = argparse.ArgumentParser(description="提取网页标题和链接")
    parser.add_argument("url", help="网页的 HTTP 或 HTTPS 地址")
    args = parser.parse_args()
    try:
        info = WebInfoExtractor().extract(args.url)
    except RuntimeError as exc:
        parser.exit(1, f"{exc}\n")

    print(f"标题: {info.title}")
    print(f"链接数量: {info.count}")
    for link in info.links:
        print(link)
