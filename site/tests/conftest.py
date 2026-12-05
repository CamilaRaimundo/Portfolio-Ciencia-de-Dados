"""Põe `site/` no caminho de import, para os testes acharem o pacote `gerador`."""

from __future__ import annotations

import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
if str(SITE) not in sys.path:
    sys.path.insert(0, str(SITE))
