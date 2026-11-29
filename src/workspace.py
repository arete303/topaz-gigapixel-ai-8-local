# -*- coding: utf-8 -*-
"""Topaz Gigapixel AI 8 (v3.6.8) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "Topaz Gigapixel AI 8"
    version: str = "v3.6.8"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
