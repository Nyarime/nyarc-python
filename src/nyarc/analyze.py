"""Nyarc analyze module — delegates to CLI."""
from .cli import analyze as _analyze

def analyze(path):
    return _analyze(path)
