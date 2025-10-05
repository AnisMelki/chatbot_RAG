# Chatbot RAG avec LLM Local (Ollama)

Un chatbot utilisant l'architecture RAG (Retrieval Augmented Generation) avec un LLM local via Ollama.

## Architecture RAG

Le système utilise une architecture RAG classique :
1. Ingestion des documents
2. Création de chunks
3. Génération d'embeddings
4. Stockage vectoriel
5. Recherche hybride
6. Génération de réponses

## Arborescence

```
chatbot-rag/
├── src/app/
│   ├── __init__.py          # Package initialization
│   ├── config.py            # Configuration (.env)
│   ├── ingest.py            # Document ingestion
│   ├── split.py             # Text splitting
│   ├── embeddings.py        # Embedding models
│   ├── store.py             # Vector store
│   ├── registry.py          # Index registry
│   ├── vector_index.py      # Main index
│   ├── retriever.py         # Hybrid/MMR search
│   ├── chat.py              # Response generation
│   ├── cli.py               # CLI interface
│   └── server.py            # FastAPI server
├── tests/
│   └── test_smoke.py        # Basic tests
├── scripts/
│   ├── bootstrap_ollama.ps1 # Windows setup
│   └── bootstrap_ollama.sh  # Unix setup
└── ...
```

## Flux de données

1. Ingestion (PDF/TXT) → Chunks
2. Chunks → Embeddings
3. Embeddings → Vector Store
4. Query → Hybrid Search
5. Context + Query → LLM Response

## Qualité du code

- **Ruff** : Linting Python
- **Black** : Formatage automatique
- **MyPy** : Vérification des types
- **Pytest** : Tests unitaires

## CI/CD

Pipeline GitHub Actions :
1. Lint (ruff/black)
2. Type check (mypy)
3. Tests (pytest)
4. Export requirements

## Ollama

Pré-requis :
1. Installer Ollama
2. Télécharger le modèle
3. Lancer le serveur

Voir scripts dans `scripts/` pour l'installation.

## Variables d'environnement

Copier `.env.example` vers `.env` et configurer :
- OLLAMA_HOST : URL du serveur Ollama
- MODEL : Nom du modèle
- CHROMA_DIR : Dossier ChromaDB
- EMBEDDINGS_MODEL : Modèle d'embeddings
- LOG_LEVEL : Niveau de log
- CHUNK_SIZE : Taille des chunks
- CHUNK_OVERLAP : Chevauchement

## Commandes Makefile

- `make install` : Installation des dépendances
- `make lint` : Lint + format
- `make test` : Tests unitaires
- `make serve` : Lancer l'API
- `make export-reqs` : Générer requirements.txt

## Roadmap

- [ ] Implémentation complète
- [ ] Tests de bout en bout
- [ ] Interface web
- [ ] Support multi-documents
- [ ] Optimisation recherche
- [ ] Monitoring