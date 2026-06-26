import requests

API_KEY = "9d62a61bcb710b9680f9f94fe5419a6641068116bb572eaf4e098feb9e4e516c"


def check_url(url):

    api_url = "https://www.virustotal.com/api/v3/urls"

    headers = {
        "x-apikey": API_KEY
    }

    try:

        # Submit URL
        response = requests.post(
            api_url,
            headers=headers,
            data={"url": url}
        )

        if response.status_code != 200:
            return "Unable to scan URL"

        analysis_id = response.json()["data"]["id"]

        # Get report
        report = requests.get(
            f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
            headers=headers
        )

        if report.status_code != 200:
            return "Unable to fetch report"

        stats = report.json()["data"]["attributes"]["stats"]

        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)

        if malicious > 0:
            return f"🚨 Malicious ({malicious} vendors detected)"

        elif suspicious > 0:
            return f"⚠ Suspicious ({suspicious} vendors detected)"

        else:
            return "✅ Safe"

    except Exception as e:
        return f"Error: {e}"