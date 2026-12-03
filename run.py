# -*- coding: utf-8 -*-
"""一键生成并本地打开 3D 交互粒子圣诞树（支持摄像头手势，纯 Python 3 标准库，无需 pip）。"""
import argparse
import functools
import http.server
import os
import socket
import threading
import webbrowser
from pathlib import Path

import make_christmas_tree


def find_free_port(preferred: int = 8765) -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        if s.connect_ex(("127.0.0.1", preferred)) != 0:
            return preferred
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main():
    parser = argparse.ArgumentParser(description="生成并运行 3D 交互手势粒子圣诞树")
    parser.add_argument("--port", type=int, default=8765, help="本地预览端口（默认 8765）")
    parser.add_argument("--no-browser", action="store_true", help="不自动打开浏览器")
    parser.add_argument("--build-only", action="store_true", help="仅生成 christmas_tree.html 不启动本地服务")
    args = parser.parse_args()

    make_christmas_tree.main()
    html_name = make_christmas_tree.OUTPUT_NAME
    root_dir = Path(__file__).resolve().parent

    if args.build_only:
        print(f"已完成生成：{(root_dir / html_name)}")
        return

    port = find_free_port(args.port)
    url = f"http://127.0.0.1:{port}/{html_name}"
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root_dir))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)

    print(f"圣诞树已启动：{url}")
    print("提示：通过本地 localhost 打开可正常启用摄像头手势交互。按 Ctrl+C 结束服务。")

    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止服务。")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
