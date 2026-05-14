import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def get_html(url):

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=10
        )

        print("STATUS:", response.status_code)

        print(response.text[:500])

        return response.text

    except Exception as e:
        print(e)

    return None