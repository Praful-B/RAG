rag-app/
├── app/
│   ├── __init__.py              # create_app(), registers each feature's blueprint
│   ├── config.py
│   ├── extensions.py            # db connection, anthropic client, shared setup
│   │
│   ├── documents/               # FEATURE: upload and ingest
│   │   ├── routes.py            # POST /documents, GET /documents
│   │   ├── service.py           # orchestrates: extract -> chunk -> embed -> store
│   │   ├── extract.py           # PDF/PPTX -> (page, text)
│   │   ├── chunker.py
│   │   ├── models.py            # documents table
│   │   └── tests/
│   │
│   ├── chat/                    # FEATURE: ask questions
│   │   ├── routes.py            # POST /documents/<id>/ask
│   │   ├── service.py           # orchestrates: retrieve -> generate
│   │   ├── retriever.py
│   │   ├── generator.py
│   │   └── tests/
│   │
│   ├── embeddings/              # shared by documents AND chat
│   │   ├── embedder.py
│   │   ├── models.py            # chunks table (text + vector)
│   │   └── tests/
│   │
│   └── auth/                    # FEATURE: later, users and login
│       ├── routes.py
│       ├── service.py
│       └── models.py
│
├── uploads/
├── .env
├── requirements.txt
├── docker-compose.yml
└── run.py