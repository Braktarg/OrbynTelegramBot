"""Prueba local del LLM sin Telegram. Uso: python scripts/test_qualifier.py "texto del lead" """
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

from src.qualifier import qualify_lead  # noqa: E402


def main() -> None:
    text = " ".join(sys.argv[1:]) or (
        "Empresa de consultoría, 15 empleados, Madrid, quieren automatizar su proceso de ventas."
    )
    result = qualify_lead(text)
    print(f"\n{result.decision}\n{result.reason}\n")


if __name__ == "__main__":
    main()
