import requests

def scan_website(url):
    try:
        response = requests.get(url, timeout=10)
        headers = response.headers

        security_headers = {
            "Content-Security-Policy": "CSP",
            "Strict-Transport-Security": "HSTS",
            "X-Content-Type-Options": "Content Type Options",
            "X-Frame-Options": "Clickjacking Protection",
            "Referrer-Policy": "Referrer Policy"
        }

        results = {}

        for header, description in security_headers.items():
            if header in headers:
                results[description] = "Present"
            else:
                results[description] = "Missing"

        return results

    except requests.RequestException as error:
        return {"Error": str(error)}
