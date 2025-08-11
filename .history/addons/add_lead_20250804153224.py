import docker
import xmlrpc.client
import time

# Step 1: Start Docker containers (if not already running)
client = docker.from_env()

# PostgreSQL container
try:
    db_container = client.containers.get("odoo-db")
    if db_container.status != "running":
        db_container.start()
        print("✅ PostgreSQL container started")
except docker.errors.NotFound:
    db_container = client.containers.run(
        "postgres:13",
        name="odoo-db",
        environment={
            "POSTGRES_DB": "postgres",
            "POSTGRES_USER": "odoo",
            "POSTGRES_PASSWORD": "odoo"
        },
        ports={'5432/tcp': 5432},
        detach=True
    )
    print("🆕 PostgreSQL container created")

# Odoo container
try:
    odoo_container = client.containers.get("odoo-crm")
    if odoo_container.status != "running":
        odoo_container.start()
        print("✅ Odoo container started")
except docker.errors.NotFound:
    odoo_container = client.containers.run(
        "odoo:16",
        name="odoo-crm",
        environment={
            "HOST": "odoo-db",
            "USER": "odoo",
            "PASSWORD": "odoo"
        },
        ports={'8069/tcp': 8069},
        links={"odoo-db": "db"},
        detach=True
    )
    print("🆕 Odoo container created")

# Wait for Odoo to fully start
print("⏳ Waiting for Odoo to be ready...")
time.sleep(30)  # Adjust based on system speed

# Step 2: XML-RPC to connect to Odoo
url = "http://localhost:8069"
db = "mydb"
username = "admin"
password = "admin"

common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
uid = common.authenticate(db, username, password, {})

if not uid:
    print("❌ Login failed — check credentials or DB name.")
    exit()

models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

# Step 3: Create a lead
lead_id = models.execute_kw(
    db, uid, password,
    'crm.lead', 'create',
    [{
        'name': "Lead from Python Script",
        'contact_name': "Alice Cooper",
        'email_from': "alice@example.com",
        'phone': "1234567890",
        'description': "Created via VS Code with Docker + XML-RPC"
    }]
)

print(f"✅ Lead created successfully with ID: {lead_id}")
