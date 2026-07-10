import requests
from config import VT_API_KEY


def check_url(url):

    api_url="https://www.virustotal.com/api/v3/urls"

    headers={
        "x-apikey":VT_API_KEY
    }


    response=requests.post(
        api_url,
        headers=headers,
        data={"url":url}
    )


    if response.status_code==200:

        result=response.json()

        return result["data"]["id"]


    return "API Error"
