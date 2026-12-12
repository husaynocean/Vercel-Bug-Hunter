"""Web review mode: checklist + rules sanity (offline, no API)."""
from pathlib import Path
import yaml
from bughunter.web import prompts as web

ROOT = Path(__file__).resolve().parents[1]


def test_web_checklist_covers_core_owasp_categories():
    cats = set(web.CHECKLIST)
    for c in ["authorization", "authentication", "injection", "secrets-and-exposure", "business-logic"]:
        assert c in cats, c
    # every category has at least one concrete check
    assert all(len(v) >= 1 for v in web.CHECKLIST.values())


def test_web_instructions_are_web_not_solidity():
    t = web.INSTRUCTIONS.lower()
    assert "authorization" in t and "local copy" in t
    # must not leak the solidity framing
    assert "foundry" not in t and "reentrancy" not in t
    # must forbid testing third-party/production systems
    assert "never" in t and ("production" in t or "live" in t)


def test_web_semgrep_rules_parse():
    d = yaml.safe_load((ROOT / "rules/semgrep/web-checklist.yaml").read_text())
    assert d["rules"]
    for r in d["rules"]:
        assert r["id"] and r["languages"] and r["metadata"]["category"] in web.CHECKLIST
