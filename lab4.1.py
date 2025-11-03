#Phase 1.1
"""
import requests
r = requests.get("http://scanme.nmap.org")
print(r.status_code)
"""
#Task 1.2
"""
import requests
r = requests.get("http://scanme.nmap.org", timeout=5)
print("Status:", r.status_code)
print("Final URL:", r.url)
print("Server header:", r.headers.get("Server"))
print("Content-Type:", r.headers.get("Content-Type"))
print("First 200 chars of body:\\n", r.text[:200].replace('\n','\\n'))
"""
