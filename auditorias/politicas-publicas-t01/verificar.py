"""Comprueba la ampliación y el banco de referencia con la biblioteca estándar."""
import collections
import json
import re
import subprocess
from pathlib import Path

BASE = "20ba72c8227ff3da4c71b4e2a9150eade5006d34"
AUDIT = "6777b411f881c485b5978b4dafdf0320ad8d9b7f"
PRINCIPAL = "auditorias/questions-v7-candidate.json"
COMPLEMENTO = "auditorias/defensor-v7-audit.json"
PROGRAMA = "hoy-estudiamos/programa.json"
HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent


def git_blob(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=REPO)


def verify():
    principal = (REPO / PRINCIPAL).read_bytes()
    complemento = (REPO / COMPLEMENTO).read_bytes()
    programa = (REPO / PROGRAMA).read_bytes()
    assert principal == git_blob(BASE, PRINCIPAL)
    assert programa == git_blob(BASE, PROGRAMA)
    base_extra = git_blob(BASE, COMPLEMENTO).rstrip()
    assert complemento.startswith(base_extra[:-1] + b",")
    principal_rows = json.loads(principal)
    extra_rows = json.loads(complemento)
    base_extra_rows = json.loads(base_extra)
    assert len(principal_rows) == 4705
    assert len(base_extra_rows) == 419
    assert extra_rows[:419] == base_extra_rows
    assert [q["id"] for q in principal_rows] == list(range(1, 4706))
    assert [q["id"] for q in extra_rows] == list(range(900001, 900001 + len(extra_rows)))

    original = principal_rows + base_extra_rows
    all_rows = principal_rows + extra_rows
    new_rows = extra_rows[419:]
    audit = git_blob(AUDIT, "auditorias/integral-calidad/SEGUIMIENTO.md").decode()
    retirements = set(json.loads(re.search(r"```json\s*(\[[\s\S]+?\])", audit)[1]))
    inactive = {q["id"] for q in all_rows if q["inactive"]}
    assert len(retirements) == 167 and retirements <= inactive
    assert inactive == {q["id"] for q in original if q["inactive"]}
    assert len(inactive) == 1187

    assert 0 < len(new_rows) <= 80 and len(all_rows) <= 15000
    assert max(len(principal), len(complemento), len(json.dumps(all_rows, ensure_ascii=False).encode())) < 8 * 1024**2
    for q in new_rows:
        assert q["inactive"] is False
        assert type(q["difficulty"]) is int and q["difficulty"] in (1, 2, 3)
        assert q["format"] in ("memoria", "inap")
        assert q["category"] == "Políticas Públicas"
        for field in ("question", "answer", "category", "topic", "subtopic", "source", "explanation", "reference"):
            assert isinstance(q[field], str) and q[field].strip(), (q["id"], field)
        assert q["source"].startswith("https://")
        assert len(q["options"]) == len(set(q["options"])) == 4
        assert q["answer"] in q["options"]
        assert all(isinstance(s, str) and s.strip() and len(s) <= 1500 for s in q["options"])
        assert len(q["question"]) <= 2000 and max(len(q["category"]), len(q["topic"])) <= 150

    base_prompts = {q["question"].strip().casefold() for q in original}
    added_prompts = {q["question"].strip().casefold() for q in new_rows}
    assert not base_prompts & added_prompts and len(added_prompts) == len(new_rows)
    live = {q["id"] for q in all_rows} - inactive
    earlier_live = {q["id"] for q in original if not q["inactive"]}
    earlier_ids = {q["id"] for q in original}
    for lesson in json.loads(programa)["published"]:
        exam = lesson["exam"]
        explicit_ids = set(exam["includeIds"])
        eligible = explicit_ids & live
        assert explicit_ids <= earlier_ids and eligible == explicit_ids & earlier_live, lesson["id"]
        assert len(eligible) >= exam["count"], lesson["id"]

    for offset in range(0, len(new_rows), 40):
        batch = new_rows[offset:offset+40]
        notes = json.loads((HERE / f"lote-{offset//40+1:02d}-revision.json").read_text())
        assert len(notes) == len(batch)
        for q, result in zip(batch, notes):
            assert q["id"] == result["id"] and q["reference"] == result["referencia"]
            assert all(result[f"lectura_{key}"]["resultado_final"] == "APROBADA" for key in ("A", "B"))
            assert q["options"].index(q["answer"]) == result["posicion_correcta"] - 1
        assert set(collections.Counter(q["options"].index(q["answer"]) for q in batch).values()) == {10}

    print(f"{len(all_rows)} registros, {len(live)} activos, {len(inactive)} inactivos.")
    print(f"{len(original)} registros previos íntegros, {len(retirements)} bajas definitivas y {len(new_rows)} altas aprobadas.")
    print("Distribución por contenido, formato y dificultad")
    for field in ("subtopic", "format", "difficulty"):
        print(dict(collections.Counter(q[field] for q in new_rows)))


if __name__ == "__main__":
    verify()
