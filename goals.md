
## Folder Tree
inventory-app/
├── backend/               # API server, DB, auth, zeroconf, business logic
│   ├── api/               # Flask/FastAPI routes, JWT, auth decorators
│   ├── db/                # SQLAlchemy/psycopg models, migrations, seeders
│   ├── services/          # Business logic (e.g., inventory calculation, alerts)
│   └── main.py            # Entry point (starts API, DB, discovery)
│
├── frontend/              # Qt6 UI app (client), uses backend API
│   ├── ui/                # Qt Designer `.ui` files, compiled widgets
│   ├── core/              # App logic (network calls, state mgmt)
│   ├── utils/             # Helpers (parsers, validators, JWT token storage)
│   └── main.py            # Launches Qt app, handles login → main window
│
└── shared/                # Common types, schemas, enums
    ├── models.py          # Shared dataclasses (e.g., Employee, Item)
    └── auth.py          # Shared JWT decode/verify, role helpers