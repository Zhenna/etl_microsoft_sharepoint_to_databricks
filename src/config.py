import os
from dataclasses import dataclass

@dataclass
class Settings:
    tenant_id: str
    client_id: str
    client_secret: str
    site_hostname: str
    site_path: str
    file_path: str
    sheet_name: str
    target_table: str
    use_db_secrets: bool = False
    secret_scope: str = "spn-akv"  # AKV-backed scope name in Databricks

def from_env(use_db_secrets: bool = False, secret_scope: str = "spn-akv") -> Settings:
    if use_db_secrets:
        # running on Databricks: read from secret scope
        tenant_id = dbutils.secrets.get(secret_scope, "tenant_id")  # type: ignore
        client_id = dbutils.secrets.get(secret_scope, "client_id")  # type: ignore
        client_secret = dbutils.secrets.get(secret_scope, "client_secret")  # type: ignore
    else:
        tenant_id = os.getenv("TENANT_ID", "")
        client_id = os.getenv("CLIENT_ID", "")
        client_secret = os.getenv("CLIENT_SECRET", "")

    return Settings(
        tenant_id=tenant_id,
        client_id=client_id,
        client_secret=client_secret,
        site_hostname=os.getenv("SITE_HOSTNAME", ""),
        site_path=os.getenv("SITE_PATH", ""),
        file_path=os.getenv("FILE_PATH", ""),
        sheet_name=os.getenv("SHEET_NAME", "Sheet1"),
        target_table=os.getenv("TARGET_TABLE", "prod.sharepoint_etl.sheet_bronze"),
        use_db_secrets=use_db_secrets,
        secret_scope=secret_scope,
    )
