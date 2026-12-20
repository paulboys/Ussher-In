import sys, json
sys.path.insert(0, r"C:\Users\User\Documents\UssherIn\08_working_scratch\pipeline_scripts")
import draft_translator_notes as dn
from translation_adapters import SLIM_CLI_ARGS
adapter, model = dn._build_adapter("anthropic", "claude-opus-4-8")
adapter.extra_cli_args = SLIM_CLI_ARGS
us = {u["segment_id"]: u for u in dn.load_units(dn.DEFAULT_SEGMENTS, dn.DEFAULT_RECONCILED)}
u = us["seg_p0056_fn_001"]
orig = dn._PROMPT
variant = orig.replace(
    "the form of a proper or place name,",
    "the form of a proper or place name (including a title or name kept in Latin with a bracketed gloss: say what it denotes),")
assert variant != orig
for label, prompt in [("control", orig), ("control", orig), ("variant", variant), ("variant", variant)]:
    dn._PROMPT = prompt
    r = dn.draft_unit(adapter, u, "claude-opus-4-8")
    print(label, r["status"], "|", r["anchor"], "|", r["note"], "| $%.3f" % r["usage"]["total_cost_usd"], flush=True)
