"""Nyarc unpack module — delegates to CLI."""
from .cli import unpack as _unpack

def unpack(firmware_path, output_dir=None):
    return _unpack(firmware_path, output_dir)
