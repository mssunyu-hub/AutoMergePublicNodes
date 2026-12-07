# main.py
import requests
import re
import json
import time

# 节点源列表
SOURCES = [
    "https://raw.githubusercontent.com/...",
    "https://...",
]

def fetch_nodes():
    nodes = set()
    for url in SOURCES:
        try:
            r = requests.get(url, timeout=30)
            for line in r.text.split('\n'):
                line = line.strip()
                if line.startswith('vless://') or line.startswith('vmess://') or line.startswith('trojan://') or line.startswith('ss://'):
                    nodes.add(line)
        except Exception as e:
            print(f"Error fetching {url}: {e}")
    return nodes

def main():
    nodes = fetch_nodes()
    with open('nodes.txt', 'w') as f:
        for n in nodes:
            f.write(n + '\n')
    print(f"Collected {len(nodes)} nodes")
    # 保存到 GitHub Pages 或 Artifacts

if __name__ == '__main__':
    main()
