import argparse, os
from dotenv import load_dotenv

from src.sp_sync.config import from_env
from src.sp_sync.graph import get_graph_token, get_site_and_drive, get_used_range_values
from src.sp_sync.pull_sheet import values_to_dataframe
from src.sp_sync.write_delta import write_delta_from_pdf


def parse_args():
    p = argparse.ArgumentParser(description="Pull SharePoint worksheet → Delta")
    p.add_argument(
        "--use-db-secrets",
        action="store_true",
        help="Read TENANT/CLIENT/SECRET from a Databricks secret scope",
    )
    p.add_argument("--secret-scope", default="spn-akv")
    return p.parse_args()


def main():
    # Load .env if present (no-op on Databricks)
    load_dotenv()
    args = parse_args()

    cfg = from_env(use_db_secrets=args.use_db_secrets, secret_scope=args.secret_scope)

    token = get_graph_token(cfg.tenant_id, cfg.client_id, cfg.client_secret)
    headers = {"Authorization": f"Bearer {token}"}

    sd = get_site_and_drive(headers, cfg.site_hostname, cfg.site_path)
    values = get_used_range_values(
        headers, sd["drive"]["id"], cfg.file_path, cfg.sheet_name
    )

    pdf = values_to_dataframe(values)
    write_delta_from_pdf(pdf, cfg.target_table)
    print(f"✔ Wrote {len(pdf):,} rows to {cfg.target_table}")


if __name__ == "__main__":
    main()
