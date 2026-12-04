"""Verifica las altas del Tema 2 y su conservación de la base aprobada."""
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import unicodedata

BASE = "1ed0ed645d7519bd77b595afd6362fe3e50dc4f4"
PRINCIPAL = "auditorias/questions-v7-candidate.json"
COMPLEMENTO = "auditorias/defensor-v7-audit.json"
PROGRAMA = "hoy-estudiamos/programa.json"
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
TEMA = "Tema 2 · Política económica, política fiscal y unidad de mercado"
SECCIONES = (
    "Política económica actual",
    "Política presupuestaria",
    "Evolución y distribución del gasto público",
    "Política fiscal",
    "Unidad de mercado",
)
LOT_SIZE = 36


def base_blob(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=REPO)


def normalizar(texto):
    return " ".join(re.findall("[a-z0-9]+", "".join(
        letra for letra in unicodedata.normalize("NFKD", texto.casefold())
        if not unicodedata.combining(letra)
    )))


def comprobar():
    bruto = (REPO / PRINCIPAL).read_bytes()
    assert bruto == base_blob(PRINCIPAL)
    assert (REPO / PROGRAMA).read_bytes() == base_blob(PROGRAMA)

    principal = json.loads(bruto)
    complemento_base = base_blob(COMPLEMENTO).rstrip()
    complemento_actual = (REPO / COMPLEMENTO).read_bytes()
    assert complemento_actual.startswith(complemento_base[:-1] + b",")
    complemento = json.loads(complemento_actual)
    anteriores = json.loads(complemento_base)
    assert len(principal) == 4705 and len(anteriores) == 499
    assert complemento[:len(anteriores)] == anteriores
    assert [q["id"] for q in complemento] == list(range(900001, 900001 + len(complemento)))

    nuevas = complemento[len(anteriores):]
    assert len(nuevas) in (LOT_SIZE, 2 * LOT_SIZE)
    assert [q["id"] for q in nuevas] == list(range(900500, 900500 + len(nuevas)))
    assert [SECCIONES.index(q["subtopic"]) for q in nuevas] == sorted(SECCIONES.index(q["subtopic"]) for q in nuevas)
    previas = principal + anteriores
    assert len(previas) == 5204
    ocupados = {normalizar(q["question"]) for q in previas}
    for q in nuevas:
        for campo in ("question", "answer", "category", "topic", "subtopic", "source", "explanation", "reference"):
            assert isinstance(q[campo], str) and q[campo].strip(), (q["id"], campo)
        assert q["category"] == "Políticas Públicas" and q["topic"] == TEMA
        assert type(q["difficulty"]) is int and q["difficulty"] in (1, 2, 3)
        assert q["format"] in ("memoria", "inap") and q["inactive"] is False
        assert q["source"].startswith("https://")
        assert len(q["options"]) == len(set(q["options"])) == 4 and q["answer"] in q["options"]
        assert all(isinstance(s, str) and s.strip() and len(s) <= 1500 for s in q["options"])
        assert len(q["question"]) <= 2000 and max(len(q["category"]), len(q["topic"])) <= 150
        normalizada = normalizar(q["question"])
        assert normalizada not in ocupados, q["id"]
        ocupados.add(normalizada)

    bajas = {q["id"] for q in principal + complemento if q["inactive"]}
    assert bajas == {q["id"] for q in previas if q["inactive"]} and len(bajas) == 1187
    assert len(principal + complemento) <= 15000
    assert len(json.dumps(principal + complemento, ensure_ascii=False).encode()) < 8 * 1024**2
    for offset in range(0, len(nuevas), LOT_SIZE):
        lote = nuevas[offset:offset+LOT_SIZE]
        notas = json.loads((HERE / f"lote-{offset//LOT_SIZE+1:02d}-revision.json").read_text())
        assert len(notas) == LOT_SIZE
        for q, nota in zip(lote, notas):
            assert q["id"] == nota["id"] and q["reference"] == nota["referencia"] and q["source"] == nota["fuente"]
            assert all(nota[f"lectura_{key}"]["resultado_final"] == "APROBADA" for key in ("A", "B"))
            assert q["options"].index(q["answer"]) == nota["posicion_correcta"] - 1
        assert Counter(q["options"].index(q["answer"]) for q in lote) == {i: LOT_SIZE // 4 for i in range(4)}

    print(f"{len(previas)} registros previos íntegros, {len(bajas)} inactivos y {len(nuevas)} altas aprobadas.")
    print(f"{len(principal + complemento)} registros, {len(principal + complemento) - len(bajas)} activos.")
    for campo in ("subtopic", "format", "difficulty"):
        print(dict(Counter(q[campo] for q in nuevas)))


if __name__ == "__main__":
    comprobar()
