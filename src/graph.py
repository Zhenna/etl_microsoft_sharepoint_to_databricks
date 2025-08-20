import msal, requests


def get_graph_token(tenant_id: str, client_id: str, client_secret: str) -> str:
    app = msal.ConfidentialClientApplication(
        client_id=client_id,
        client_credential=client_secret,
        authority=f"https://login.microsoftonline.com/{tenant_id}",
    )
    tok = app.acquire_token_for_client(scopes=["https://graph.microsoft.com/.default"])
    if "access_token" not in tok:
        raise RuntimeError(f"Graph auth failed: {tok}")
    return tok["access_token"]


def get_site_and_drive(headers: dict, site_hostname: str, site_path: str) -> dict:
    site = requests.get(
        f"https://graph.microsoft.com/v1.0/sites/{site_hostname}:/sites{site_path}",
        headers=headers,
        timeout=30,
    ).json()
    drive = requests.get(
        f"https://graph.microsoft.com/v1.0/sites/{site['id']}/drive",
        headers=headers,
        timeout=30,
    ).json()
    return {"site": site, "drive": drive}


def get_used_range_values(
    headers: dict, drive_id: str, file_path: str, sheet_name: str
):
    # Fast path: valuesOnly (avoid downloading .xlsx bytes)
    url = (
        f"https://graph.microsoft.com/v1.0/drives/{drive_id}/root:/{file_path}"
        f":/workbook/worksheets('{sheet_name}')/usedRange(valuesOnly=true)?$select=values"
    )
    r = requests.get(url, headers=headers, timeout=60)
    r.raise_for_status()
    return r.json().get("values", [])
