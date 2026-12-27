"""Offline regression suite for the skill distribution and evidence gate."""
from datetime import date
import copy
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / "skills/kavri-enterprise-security"
sys.path.insert(0, str(ROOT / "scripts"))
import kavri as k

SHA = "a" * 40
EXTRA = ["FIN", "MOBILE", "NEXT"]
TODAY = date(2026, 12, 27)


class Package(unittest.TestCase):
    def test_metadata(self):
        self.assertEqual(k.read(REPO / "gemini-extension.json")["version"],
                         (ROOT / "VERSION").read_text().strip())
        self.assertTrue((ROOT / "SKILL.md").read_text().startswith("---\nname: " + ROOT.name + "\n"))
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (REPO / "LICENSE").read_bytes())

    def test_references(self):
        for file in REPO.rglob("*.md"):
            self.assertFalse(file.is_symlink())
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if link.startswith("https://"):
                    continue
                target = (file.parent / link.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT if file.is_relative_to(ROOT) else REPO), file)
                self.assertTrue(target.exists(), (file, link))

    def test_controls(self):
        cfg, controls, tests = k.catalog()
        self.assertEqual(set(cfg["modules"].values()),
                         {p.relative_to(ROOT).as_posix() for p in (ROOT / "references").glob("*.md")})
        self.assertEqual({c[0] for c in controls.values()}, set(cfg["modules"]))
        self.assertEqual({v[0].split("-")[0] for v in tests.values()}, set(cfg["modules"]))
        for path in cfg["modules"].values():
            self.assertIn(path, (ROOT / "checklists/index.md").read_text())
        self.assertEqual(len(k.plan("K5", EXTRA, SHA, "ci")["controles"]), 100)

    def test_profiles(self):
        cfg = k.catalog()[0]
        last = set()
        for level in k.LEVELS:
            plan = k.plan(level, [], SHA, "ci")
            self.assertTrue(last < set(plan["pareceres"]))
            last = set(plan["pareceres"])
        self.assertTrue({"DB", "FILE", "AUTH", "API"} <= set(k.selection(cfg, "K1", ["MOBILE"])))
        with self.assertRaises(ValueError):
            k.selection(cfg, "K2", ["INVALID"])

    def test_install_in_empty_directory(self):
        with TemporaryDirectory() as tmp:
            target = shutil.copytree(ROOT, Path(tmp) / "copy")
            cmd = [sys.executable, "-I", str(target / "scripts/kavri.py")]
            args = ["--file", "plan.json", "--profile", "K3", "--commit", SHA, "--env", "ci"]
            def run(action):
                return subprocess.run(cmd + [action] + args, cwd=tmp, capture_output=True, text=True)
            self.assertEqual(run("plan").returncode, 0)
            self.assertNotEqual(run("plan").returncode, 0)
            self.assertIn("**Pendente**", run("check").stdout)
            self.assertNotEqual(run("check").returncode, 0)
            (target / "references/01-auth.md").unlink()
            self.assertNotEqual(run("check").returncode, 0)

    def test_duplicate_keys(self):
        with TemporaryDirectory() as tmp:
            sample = Path(tmp) / "input.json"
            sample.write_text('{"id":1,"id":2}')
            with self.assertRaises(ValueError):
                k.read(sample)


class Evidence(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.directory = Path(folder.name)
        self.expected = k.plan("K5", EXTRA, SHA, "ci")
        self.data = copy.deepcopy(self.expected)
        self.rows = self.data["controles"]
        self.tests = k.catalog()[2]
        for key in self.data["pareceres"]:
            self.data["pareceres"][key] = "fixture"
        for cid, row in self.rows.items():
            row.update(estado="aprovado", dono="fixture-a", revisor="fixture-b",
                       motivo="synthetic", risco="simulado", prazo="2027-01-01")
            for tid in row["testes"]:
                row["testes"][tid] = {k: v[0] if isinstance(v, list) else v
                                      for k, v in self.tests[tid][2].items()}
            self.write(cid)

    def write(self, cid, **changes):
        row = self.rows[cid]
        proof = dict(id=cid, ambiente="ci", revisao=SHA, estado=row["estado"],
                     testes=row["testes"], data=TODAY.isoformat(), referencia="fixture")
        proof.update(changes)
        path = self.directory / (cid + ".json")
        path.write_text(json.dumps(proof))
        row["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        return path

    def errors(self):
        return k.evaluate(self.data, self.expected, self.directory, TODAY)

    def test_all_modules_with_synthetic_evidence(self):
        self.assertEqual(self.errors(), [])

    def test_missing_or_modified_proof(self):
        path = self.write("KAVRI-AI-003")
        path.write_text("{}")
        self.assertTrue(self.errors())
        path.unlink()
        self.assertTrue(self.errors())

    def test_stale_or_different_revision(self):
        for change in [dict(revisao="b"*40), dict(ambiente="qa"), dict(data="2030-01-01")]:
            self.write("KAVRI-AI-003", **change)
            self.assertTrue(self.errors())

    def test_scope(self):
        self.rows.pop("KAVRI-AI-003")
        with self.assertRaises(ValueError):
            self.errors()

    def test_mandatory_review(self):
        self.data["pareceres"]["escopo"] = ""
        self.assertTrue(self.errors())
        self.data["pareceres"]["escopo"] = "fixture"
        row = self.rows["KAVRI-RISK-004"]
        row["revisor"] = " Fixture-A "
        self.assertTrue(self.errors())
        row.update(revisor="fixture-b", prazo="2026-12-26")
        self.assertTrue(self.errors())

    def test_non_final_states(self):
        for state in set(k.STATES) - {"aprovado", "na"}:
            self.rows["KAVRI-WEB-001"]["estado"] = state
            self.assertTrue(self.errors())

    def test_justified_waiver(self):
        cid = "KAVRI-API-002"
        self.rows[cid]["testes"]["T06"] = {"na": True}
        self.write(cid)
        self.assertTrue(self.errors())
        self.write(cid, dispensas={"T06": "contrato moderno"})
        self.assertEqual(self.errors(), [])

    def test_disallow_scope_exemption(self):
        cid = "KAVRI-RISK-004"
        self.rows[cid].update(estado="na", testes={"T37": {}})
        self.write(cid)
        self.assertTrue(self.errors())

    def test_k5_gateway_requires_observation(self):
        cid = "KAVRI-FILE-004"
        self.rows[cid]["testes"]["T26"] = {"na": True}
        self.write(cid, dispensas={"T26": "fixture"})
        self.assertTrue(self.errors())

    def test_mandatory_risk_contract(self):
        cid = "KAVRI-RISK-004"
        self.rows[cid]["testes"]["T37"] = {"na": True}
        self.write(cid, dispensas={"T37": "fixture"})
        self.assertTrue(self.errors())

    def test_numeric_bool_confusion(self):
        self.assertFalse(k.observed({"n": False}, {"n": 0}))
        self.assertFalse(k.observed({"n": 1}, {"n": True}))
        self.assertFalse(k.observed({"n": 401}, {"n": [403, 404]}))
        self.assertTrue(k.observed({"n": 404}, {"n": [403, 404]}))


def contract_case(tid, spec):
    def test(self):
        result = {key: v[0] if isinstance(v, list) else v for key, v in spec.items()}
        self.assertTrue(k.observed(result, spec))
        for key in spec:
            self.assertFalse(k.observed({**result, key: None}, spec))
            self.assertFalse(k.observed({a: b for a, b in result.items() if a != key}, spec))
        self.assertFalse(k.observed({**result, "extra": True}, spec))
    return test


class Contracts(unittest.TestCase):
    """Check the validator using synthetic observations only."""


for tid, (_, _, spec) in k.catalog()[2].items():
    setattr(Contracts, "test_" + tid, contract_case(tid, spec))
