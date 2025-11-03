#Task 2.1
"""
#!/usr/bin/env python3
# lab4-1_get.py
import requests
import sys

def simple_get(url):
    try:
        r = requests.get(url, timeout=5, allow_redirects=True)
        print(f"[+] URL: {url}")
        print(f"    Status Code: {r.status_code}")
        print(f"    Final URL:   {r.url}")
        print(f"    Content-Type: {r.headers.get('Content-Type', 'N/A')}")
        print(f"    Server:       {r.headers.get('Server', 'N/A')}")
        print(f"    Content-Length: {r.headers.get('Content-Length', 'Unknown')}")
        return r
    except requests.exceptions.RequestException as e:
        print(f"[!] Request error for {url}: {e}")
        return None

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python lab1_get.py <url>")
        sys.exit(1)
    simple_get(sys.argv[1])
"""
#Task 2.2
#!/usr/bin/env python3
# lab4-1_collect_headers.py
import requests, json, sys

def collect(urls, out_file="headers.json"):
    results = []
    for url in urls:
        try:
            r = requests.get(url, timeout=5)
            results.append({
                "url": url,
                "status": r.status_code,
                "final_url": r.url,
                "server": r.headers.get("Server"),
                "content_type": r.headers.get("Content-Type"),
                "content_length": r.headers.get("Content-Length")
            })
        except requests.exceptions.RequestException as e:
            results.append({"url": url, "error": str(e)})
    with open(out_file, "w") as fh:
        json.dump(results, fh, indent=2)
    print(f"Wrote {len(results)} entries to {out_file}")

if __name__ == '__main__':
    urls = sys.argv[1:]
    if not urls:
        print("Usage: python lab1_collect_headers.py <url1> <url2> ...")
        sys.exit(1)
    collect(urls)