import requests

def groups_dict(token: str) -> dict:
    url = "https://graph.microsoft.com/v1.0/me/memberOf"
    headers = {"Authorization": f"Bearer {token}"}
    groups = {}

    while url:
        data = requests.get(url, headers=headers).json()
        for item in data["value"]:
            groups[item["id"]] = item["displayName"]
        url = data.get("@odata.nextLink")

    return groups
