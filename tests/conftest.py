import sys
from pathlib import Path

# Garante que o diretório raiz do projeto esteja no sys.path quando o pytest roda
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
