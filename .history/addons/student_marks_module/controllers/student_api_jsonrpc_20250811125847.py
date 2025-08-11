import json
import requests

ODOO_URL = "http://localhost:8069"
DB = "postgres"
USERNAME = "ammarahmed1448@gmail.com"
PASSWORD = "odoo"


# 1. Authenticate and get UID
def authenticate():
    url = f"{ODOO_URL}/jsonrpc"
    payload = {
        "jsonrpc": "2.0",
        "method": "call",
        "params": {
            "service": "common",
            "method": "login",
            "args": [DB, USERNAME, PASSWORD]
        },
        "id": 1,
    }

    res = requests.post(url, json=payload).json()
    return res["result"]