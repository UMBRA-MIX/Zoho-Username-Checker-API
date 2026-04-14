import re
import sys
import requests

URL1 = "https://accounts.zoho.com/register/script?temp_redirect=true&load_country=false&servicename=VirtualOffice&loadcss=false&mobile_only=true&mode=23&use_ott=true&serviceurl=https://mailadmin.zoho.com/hosting"
URL2 = "https://accounts.zoho.com/webclient/v1/register/field/validate"
REF = "https://www.zoho.com/mail/signup.html"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
#@pyat7x
def prepare():
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Referer": REF})
    r = s.get(URL1, timeout=15)
    t = re.search(r"var temp_token\s*=\s*'([a-f0-9]+)'", r.text).group(1)
    return s, t

def verify(names):
    s, t = prepare()
    for n in names:
        p = {"signupvalidate": {"username": n, "servicename": "VirtualOffice", "serviceurl": "/"}}
        h = {
            "Z-Authorization": f"Zoho-ticket {t}",
            "Origin": "https://www.zoho.com",
            "Referer": REF,
            "X-Requested-With": "XMLHttpRequest"
        }
        r = s.post(URL2, json=p, headers=h, timeout=15)
        d = r.json()
        print(d)
#3LAA7X
user=input("USER : ? ")
verify(user)