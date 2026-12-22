# Web Info Extractor

命令行工具，输出网页标题、去重后的链接数量和每行一个的链接。没有标题时标题留空，没有有效链接时数量为 0。

工具使用 requests 获取网页，用 BeautifulSoup 解析 HTML 中的 `a` 标签。相对链接以重定向后的最终网址为基准。工具跳过空地址、非 HTTP/HTTPS 地址和主机名格式无效的链接，按完整 URL 字符串去重，保留首次出现的顺序。它不会逐个访问链接或执行 JavaScript。

## 安装

安装 Python 3.12 和 [uv](https://docs.astral.sh/uv/getting-started/installation/)，在项目根目录运行以下命令，按 uv.lock 安装依赖。

```powershell
uv sync --locked
```

## 运行

```powershell
uv run web-info-extractor https://example.com/
```

将示例网址替换为要提取的完整网址。连接和读取超时均设为 10 秒。请求失败或服务器返回 HTTP 4xx、5xx 时，程序向标准错误输出原因并以状态码 1 退出。
