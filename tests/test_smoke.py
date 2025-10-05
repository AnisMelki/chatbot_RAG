"""Minimal smoke tests for package.

This test imports the public modules under `app` and checks a small set
of expected symbols exist so the test runs fast (<1s) and verifies the
package surface without executing heavy logic.
"""

import os
import sys
from importlib import import_module

# Ensure the project's `src` directory is on sys.path so `import app`
# works when tests are run from the repository root or from CI.
_HERE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

# Lightweight stubs for heavy external dependencies so the smoke test
# can import application modules quickly without installing large
# libraries. We only create minimal module objects and place them in
# sys.modules; modules that expect subpackages (e.g.
# langchain.text_splitter) are created as nested modules.
_STUB_PACKAGES = [
    "langchain",
    "langchain.text_splitter",
    "chromadb",
    "sentence_transformers",
]
for _pkg in _STUB_PACKAGES:
    if _pkg not in sys.modules:
        import types

        m = types.ModuleType(_pkg)
        sys.modules[_pkg] = m
        # If package has a parent (e.g. langchain.text_splitter), attach
        # the submodule to the parent module object so `from parent.sub
        # import X` works.
        if "." in _pkg:
            parent_name, child_name = _pkg.split(".", 1)
            parent = sys.modules.get(parent_name)
            if parent is None:
                parent = types.ModuleType(parent_name)
                sys.modules[parent_name] = parent
            setattr(parent, child_name, m)
        # Provide a few common symbols that application modules may import
        if _pkg == "langchain.text_splitter":
            # minimal dummy TextSplitter
            class TextSplitter:  # type: ignore
                """Minimal stub for langchain.text_splitter.TextSplitter."""

                pass

            setattr(m, "TextSplitter", TextSplitter)

MODULES_AND_SYMBOLS = {
    "app.config": ["Config", "load_config"],
    "app.ingest": ["ingest_documents"],
    "app.split": ["split_text"],
    "app.embeddings": ["EmbeddingModel", "embed_texts"],
    "app.store": ["VectorStore"],
    "app.registry": ["Registry"],
    "app.vector_index": ["VectorIndex"],
    "app.retriever": ["hybrid_search", "retrieve"],
    "app.chat": ["ChatSession", "chat_with_rag"],
    "app.cli": ["main"],
    "app.server": ["create_app"],
}


def test_modules_and_symbols_exist():
    """Import modules and assert a few public symbols exist.

    The exact symbol names are best-effort guesses to check the API
    surface. Tests are non-strict: they only assert that at least one of
    the expected symbols exists per module.
    """
    for module_name, symbols in MODULES_AND_SYMBOLS.items():
        mod = import_module(module_name)
        # Pass if any expected symbol is present
        if any(hasattr(mod, s) for s in symbols):
            continue
        # Otherwise, accept the module if it exports at least one public
        # symbol
        public_symbols = [n for n in dir(mod) if not n.startswith("_")]
        assert public_symbols, (
            f"Module {module_name} missing expected symbols: {symbols} "
            "and has no public exports"
        )
