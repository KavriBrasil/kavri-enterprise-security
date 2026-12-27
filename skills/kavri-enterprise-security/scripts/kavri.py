"""Offline evidence checklist. Python 3.10+. No network calls or application access."""
import argparse
from collections import Counter
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
STATES = ("documentado", "implementado", "verificado", "aprovado",
          "pendente", "excecao", "na", "falhou")
LEVELS = {
    "K1": ["escopo"],
    "K2": ["sessoes"],
    "K3": ["isolamento"],
    "K4": ["impacto", "recuperacao", "auditoria_externa"],
    "K5": ["alcadas", "emergencia", "retorno"]
}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "chave JSON duplicada")
    return obj


def read(path):
    require(path.stat().st_size <= 2_000_000, "arquivo excede 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def catalog():
    for name in ("SKILL.md", "VERSION", "LICENSE", "checklists/index.md", "profiles/README.md",
                 "policies/evidencias.md", "policies/privacidade.md", "policies/referencias.md",
                 "templates/operacao.md", "templates/relatorio.md"):
        resource = ROOT / name
        require(resource.is_file() and resource.stat().st_size > 0, name)
    cfg = read(ROOT / "profiles/catalog.json")
    tests = read(ROOT / "checklists/contracts.json")
    controls = {}
    for key, file in cfg["modules"].items():
        lines = (ROOT / file).read_text(encoding="utf-8").splitlines()
        for line in lines:
            if line.startswith("| KAVRI-"):
                cid, label, rule, proof = line.strip("|").split(" | ")
                cid = cid.strip()
                require(re.fullmatch(f"KAVRI-{key}-[0-9]{{3}}", cid)
                        and cid not in controls and all(x.strip() for x in (label, rule, proof)), file)
                controls[cid] = (key, label, proof.strip())
    require(len(cfg["modules"]) == 18 and len(controls) == 100, "catálogo incompleto")
    require(set(tests) == {f"T{i:02}" for i in range(1, 38)}, "matriz incompleta")
    for ref, title, expected in tests.values():
        require("KAVRI-" + ref in controls and title and expected, ref)
    return cfg, controls, tests


def selection(cfg, level, extra):
    selected = set(cfg["profiles"][level]) | set(extra)
    require(selected <= cfg["modules"].keys(), "módulo desconhecido")
    while True:
        implied = {x for k in selected for x in cfg["requires"].get(k, [])}
        if implied <= selected:
            return sorted(selected)
        selected |= implied


def plan(level, extra, revision, environment):
    require(level in LEVELS and isinstance(extra, list), "perfil ou módulos inválidos")
    require(re.fullmatch("[a-f0-9]{40}|[a-f0-9]{64}", revision), "use SHA completo")
    require(re.fullmatch("[a-zA-Z0-9_.-]{1,64}", environment), "ambiente inválido")
    cfg, controls, tests = catalog()
    modules = selection(cfg, level, extra)
    rows = {}
    for cid, (key, label, proof) in controls.items():
        if key in modules:
            rows[cid] = dict(titulo=label, criterio=proof, estado="pendente", dono="",
                             revisor="", motivo="", prazo="", sha256="", risco="", medida="",
                             testes={t: {} for t, (ref, _, _) in tests.items()
                                     if "KAVRI-" + ref == cid})
    checks = {x: "" for k in LEVELS if k <= level for x in LEVELS[k]}
    return dict(versao=(ROOT / "VERSION").read_text().strip(), perfil=level, extras=extra,
                modulos=modules, revisao=revision, ambiente=environment,
                pareceres=checks, controles=rows)


def observed(actual, expected):
    if not isinstance(actual, dict) or actual.keys() != expected.keys():
        return False
    for k, rule in expected.items():
        options = rule if isinstance(rule, list) else [rule]
        if not any(type(actual[k]) is type(x) and actual[k] == x for x in options):
            return False
    return True


def present(value):
    return isinstance(value, str) and bool(value.strip())


def evaluate(data, expected, directory, today):
    """Validate against scope supplied separately by a trusted reviewer."""
    tests = catalog()[2]
    errors = []
    require(not directory.is_symlink(), "diretório de evidências inválido")
    mandatory = {"T37"}
    if expected["perfil"] in ("K4", "K5"):
        mandatory.update({"T25", "T26", "T28", "T36"})
    require(data.keys() == expected.keys(), "campos da avaliação")
    for k in expected.keys() - {"controles", "pareceres"}:
        require(data[k] == expected[k], "escopo divergente em " + k)
    require(data["pareceres"].keys() == expected["pareceres"].keys(), "pareceres")
    for key, value in data["pareceres"].items():
        if not present(value):
            errors.append("parecer ausente: " + key)
    rows = data["controles"]
    require(rows.keys() == expected["controles"].keys(), "cobertura divergente")
    for cid, template in expected["controles"].items():
        row = rows[cid]
        state = row["estado"]
        require(row.keys() == template.keys() and state in STATES and
                row["titulo"] == template["titulo"] and row["criterio"] == template["criterio"]
                and row["testes"].keys() == template["testes"].keys(), cid)
        if state == "na" and cid.startswith("KAVRI-RISK-"):
            errors.append(cid + " revisão de risco obrigatória")
        if state not in ("aprovado", "na"):
            errors.append(cid + " " + state)
        if state in ("excecao", "na", "aprovado", "verificado"):
            if not all(present(row[x]) for x in ("dono", "revisor", "risco", "motivo")) or (
                    row["dono"].strip().casefold() == row["revisor"].strip().casefold()):
                errors.append(cid + " revisão incompleta")
            if not present(row["prazo"]) or date.fromisoformat(row["prazo"]) < today:
                errors.append(cid + " revisão vencida ou ausente")
            if state == "excecao" and not present(row["medida"]):
                errors.append(cid + " sem compensação")
            proof = directory / (cid + ".json")
            if not proof.is_file() or proof.is_symlink() or proof.stat().st_size > 2_000_000:
                errors.append(cid + " evidência ausente ou divergente")
                continue
            raw = proof.read_bytes()
            if hashlib.sha256(raw).hexdigest() != row["sha256"]:
                errors.append(cid + " evidência ausente ou divergente")
                continue
            record = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
            binding = dict(id=cid, revisao=data["revisao"], ambiente=data["ambiente"],
                           estado=state, testes=row["testes"])
            if (any(json.dumps(record.get(k), sort_keys=True) != json.dumps(v, sort_keys=True)
                    for k, v in binding.items())
                    or not present(record.get("referencia"))
                    or date.fromisoformat(record["data"]) > today):
                errors.append(cid + " evidência fora de escopo")
            for tid, result in row["testes"].items():
                if state in ("na", "excecao"):
                    if result != {}:
                        errors.append(tid + " resultado inesperado")
                elif isinstance(result, dict) and set(result) == {"na"} and result["na"] is True:
                    if tid in mandatory:
                        errors.append(tid + " obrigatório no controle aplicável")
                    if not present(record.get("dispensas", {}).get(tid)):
                        errors.append(tid + " sem justificativa")
                elif not observed(result, tests[tid][2]) or not observed(record["testes"][tid], tests[tid][2]):
                    errors.append(tid + " observação inválida")
    if not any(row["estado"] == "aprovado" for row in rows.values()):
        errors.append("nenhum controle aprovado")
    return errors


def report(data, errors):
    rows = data["controles"]
    counts = Counter(r["estado"] for r in rows.values())
    print("# Kavri Enterprise Security", data["versao"], "·", data["perfil"])
    print("\n", date.today(), "·", data["revisao"], "·", data["ambiente"])
    print("\n**Pendente**" if errors else "\n**Registros consistentes, sujeitos a revisão humana**")
    print("\n" + " · ".join(f"{k} {counts[k]}" for k in STATES))
    print("\nMódulos — " + ", ".join(data["modulos"]))
    waived = sorted(tid for row in rows.values() for tid, value in row["testes"].items()
                    if value == {"na": True} or row["estado"] == "na")
    print("\nTestes marcados como não aplicáveis — " + (", ".join(waived) or "nenhum"))
    print("\n| Controle | Estado | Dono | Revisor | Prazo | Risco residual | Medida | Motivo | SHA-256 da prova |")
    print("|" + "---|" * 9)
    for cid, row in rows.items():
        values = [str(row[k]) for k in ("estado", "dono", "revisor", "prazo", "risco", "medida", "motivo", "sha256")]
        print("|", cid, "|", " | ".join(re.sub(r"[^\w .,/À-ÿ:-]", " ", s) for s in values), "|")
    if errors:
        print("\n## Pendências\n")
        for error in errors:
            print("-", error)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["plan", "check"])
    parser.add_argument("--profile", choices=LEVELS, required=True)
    parser.add_argument("--extra", nargs="*", default=[])
    parser.add_argument("--commit", required=True)
    parser.add_argument("--env", required=True)
    parser.add_argument("--file", required=True, type=Path)
    args = parser.parse_args()
    expected = plan(args.profile, sorted(set(args.extra)), args.commit, args.env)
    if args.command == "plan":
        with args.file.open("x", encoding="utf-8") as out:
            json.dump(expected, out, indent=2, ensure_ascii=False)
            out.write("\n")
        return 0
    data = read(args.file)
    errors = evaluate(data, expected, args.file.parent / "evidencias", date.today())
    report(data, errors)
    return int(bool(errors))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, OverflowError, AttributeError, ValueError, KeyError, TypeError, RecursionError) as exc:
        sys.exit("Entrada inválida: " + type(exc).__name__)
