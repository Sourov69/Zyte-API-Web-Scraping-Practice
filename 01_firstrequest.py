import requests
import os
from dotenv import load_dotenv
from rich import print
load_dotenv()
from base64 import b64decode

api_key = os.getenv("zapi_key")
if not api_key:
    raise Exception("no api key found")
resp = requests.post(
    "https://api.zyte.com/v1/extract",
    auth = (api_key, ""),
    json={
        "url":"https://www.ebay.com/sch/i.html?_nkw=FANUC+robot&_sacat=0&_from=R40&_udlo=2000&rt=nc&LH_Sold=1",
        "httpResponseBody": True,
    }
)
html = b64decode(resp.json()["httpResponseBody"])
print(html[:400])