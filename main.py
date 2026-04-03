import requests
from bs4 import BeautifulSoup


url = "https://smmpakpanel.com/"
session = requests.Session()

def get_csrf(response):
    soup = BeautifulSoup(response.text, "html.parser")
    return str(soup.find("input", {"name":"_csrf"}).get("value"))

def get_account_info(response):
    soup = BeautifulSoup(response.text, "html.parser")
    titles = [t.text.strip() for t in soup.select(".col-sm-4 .stats-title")]
    return {
        "Account Type":titles[0],
        "Balance":titles[1],
        "Spanding":titles[2]
    }

def smmpak(username, password):
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:149.0) Gecko/20100101 Firefox/149.0",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1"
        }
    response = session.get(url, headers=headers)
    csrf_token = get_csrf(response)
    data = {
        'LoginForm[username]': username,
        'LoginForm[password]': password,
        'LoginForm[remember]': '1',
        '_csrf': csrf_token,
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:149.0) Gecko/20100101 Firefox/149.0",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://smmpakpanel.com",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1"
        }
    response = session.post(url, headers=headers, data=data)
    if "New order" in response.text and response.status_code == 200:
        print("login Successfull")
        print(get_account_info(response))
    else:
        print(response.status_code)