import requests
API_KEY = "YOUR API KEY HERE"
ip = input("IP address daalo: ")

url = "https://api.abuseipdb.com/api/v2/check"

headers = {
    "Key": API_KEY,
    "Accept": "application/json"
}

params = {
    "ipAddress": ip,
    "maxAgeInDays": 90
}

try:
    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=10
    )

    response.raise_for_status()
    data = response.json()

    score = data["data"]["abuseConfidenceScore"]
    country = data["data"]["countryCode"]

    print("\n=== IP Report ===")
    print("IP:", ip)
    print("Country:", country)
    print("Abuse Score:", score, "/ 100")

    if score >= 50:
        print("MALICIOUS - Investigate before blocking!")
    elif score >= 10:
        print("Suspicious - Investigate")
    else:
        print("Low Abuse Score - No significant abuse reported")

except requests.exceptions.RequestException as e:
    print("API Request Error:", e)
except (KeyError, ValueError):
    print("Invalid API response")

