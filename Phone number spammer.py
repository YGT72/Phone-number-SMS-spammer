import re
import requests
import random
import time

# ---------------------------
# CONFIGURATION
# ---------------------------
RUN_LOOP = True      # Set to False to stop repeating requests
USE_PROXIES = False   # Set to False to bypass proxies
DELAY_BETWEEN_REQUESTS = 1      # seconds between each full iteration
DELAY_BEFORE_CAPTCHA_SUBMIT = 0.5  # seconds to wait before sending captcha

url = "YouCantHaveThis!"
print("number e.g 7657193704")
number = input()
ref = "No Reference For you!"

# List of proxies (replace with real ones)
proxy_list = [
    "http://123.123.123.1:8080",
    "http://123.123.123.2:8080",
    "http://123.123.123.3:8080",
]

# ---------------------------
# REQUEST FUNCTION
# ---------------------------
def send_request():
    session = requests.Session()  # keeps cookies across requests

    # Pick a random proxy if enabled
    proxies = None
    proxy_used = "None"
    if USE_PROXIES:
        proxy = random.choice(proxy_list)
        proxies = {"http": proxy, "https": proxy}
        proxy_used = proxy

    # Step 1: initial request
    payload = {"number": number, "ref": ref}
    try:
        r = session.post(url, json=payload, proxies=proxies, timeout=20)
        resp_json = r.json()
        print("Proxy:", proxy_used, "Initial response:", resp_json)
    except Exception as e:
        print("Proxy:", proxy_used, "Request failed:", e)
        return

    # Step 2: handle captcha if present
    if "captcha" in resp_json.get("error", {}):
        question = resp_json["error"]["captcha"]["question"]
        token = resp_json["error"]["captcha"]["token"]

        expr = "".join(re.findall(r"[0-9+\-*/]", question))
        answer = eval(expr)

        solve_payload = {
            "number": number,
            "ref": ref,
            "captchaToken": token,
            "captchaAnswer": str(answer)
        }

        # Optional delay before sending captcha
        time.sleep(DELAY_BEFORE_CAPTCHA_SUBMIT)

        try:
            r2 = session.post(url, json=solve_payload, proxies=proxies, timeout=20)
            print("Proxy:", proxy_used, "Final response:", r2.json())
        except Exception as e:
            print("Proxy:", proxy_used, "Captcha request failed:", e)
    else:
        print("Proxy:", proxy_used, "No captcha, full response:", resp_json)

# ---------------------------
# MAIN LOOP
# ---------------------------
while RUN_LOOP:
    send_request()
    time.sleep(DELAY_BETWEEN_REQUESTS)
