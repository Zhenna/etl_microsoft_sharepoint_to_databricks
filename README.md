# etl_microsoft_sharepoint_to_databricks

Pull a SharePoint worksheet via Microsoft Graph and write directly to a Unity Catalog Delta table.

## Setup

### Option A: Run on Databricks (recommended)
1. Create an **AKV-backed secret scope** (e.g., `spn-akv`) with keys:
   - `tenant_id`, `client_id`, `client_secret`
2. In a notebook:
   ```python
   %pip install msal openpyxl pandas
   dbutils.library.restartPython()
