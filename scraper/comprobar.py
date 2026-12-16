"""Revisa data/estado.json y termina con error si alguna fuente necesita atención.

GitHub Actions envía un email automático al dueño del repositorio cuando un paso falla,
así que este script es el sistema de avisos: si no llega ningún email, todo va bien.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

# Fuentes "agregadoras": si pasan varios días sin traer nada, probablemente han cambiado su web
AGREGADORAS = {"ical", "luma_cercanos", "meetup_buscar", "eventbrite"}
DIAS_AVISO = 5


def main() -> int:
    estado = json.loads((Path(__file__).resolve().parent.parent / "data" / "estado.json").read_text(encoding="utf-8"))
    problemas = []
    for f in estado["fuentes"]:
        if not f["ok"] and f["dias_sin_eventos"] >= 2:
            problemas.append(f"✗ {f['nombre']}: falla desde hace {f['dias_sin_eventos']} días → {f['error']}")
        elif f["tipo"] in AGREGADORAS and f["dias_sin_eventos"] >= DIAS_AVISO:
            problemas.append(f"⚠ {f['nombre']}: lleva {f['dias_sin_eventos']} días sin traer eventos")
    if problemas:
        print("Fuentes que necesitan revisión:\n" + "\n".join(problemas))
        print("\nQué hacer: abre sources.yaml y revisa la URL de esa fuente, o desactívala con 'activa: false'.")
        return 1
    print("✓ Todas las fuentes funcionan")
    return 0


if __name__ == "__main__":
    sys.exit(main())
