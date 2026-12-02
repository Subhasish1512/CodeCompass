"""
Parsing module for CodeCompass.

Provides language-agnostic parsing interface and multi-language implementations
using tree-sitter.
"""

from .dataclasses import EdgeKind, ParsedFile, ParsedSymbol, RawEdge, SymbolKind
from .java_parser import JavaParser
from .languages import SUPPORTED_LANGUAGES, get_language_for_file, is_supported
from .protocol import LanguageParser
from .python_parser import PythonParser
from .registry import (
    UnsupportedLanguageError,
    get_language_hint,
    get_parser_for_file,
    get_supported_languages,
)

__all__ = [
    "LanguageParser",
    "PythonParser",
    "JavaParser",
    "ParsedFile",
    "ParsedSymbol",
    "RawEdge",
    "SymbolKind",
    "EdgeKind",
    "get_language_for_file",
    "is_supported",
    "SUPPORTED_LANGUAGES",
    "get_parser_for_file",
    "get_supported_languages",
    "get_language_hint",
    "UnsupportedLanguageError",
]