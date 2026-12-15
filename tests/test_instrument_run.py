"""The launcher's root-span patches and its entry point, without running either project."""

import sys
import types
from types import SimpleNamespace

import pytest

from evalobs import instrument_run

pytestmark = pytest.mark.anyio


async def test_agent_ask_gets_a_root_span_with_the_answer_shape(spans, monkeypatch):
    from sec_mcp_agent.agent.agent import Agent

    async def ask(self, question):
        return SimpleNamespace(grounded=True, citations=[1, 2], tool_calls=[1])

    monkeypatch.setattr(Agent, "ask", ask)
    instrument_run.patch_roots()
    answer = await Agent.ask(object(), "What drove revenue?")
    assert answer.grounded
    [s] = spans.get_finished_spans()
    assert s.name == "agent.ask"
    assert s.attributes["agent.citations"] == 2 and s.attributes["agent.tool_calls"] == 1


@pytest.fixture
def fake_graph(monkeypatch):
    graph = types.ModuleType("fraud_agents.graph")

    class Investigator:
        async def investigate(self, transaction_id):
            report = SimpleNamespace(verdict="fraud", fraud_type="card_testing")
            return SimpleNamespace(rounds=2, approved=True, report=report)

    async def single_agent(*args, **kwargs):
        return "baseline"

    graph.Investigator = Investigator
    graph.single_agent = single_agent
    package = types.ModuleType("fraud_agents")
    package.graph = graph
    monkeypatch.setitem(sys.modules, "fraud_agents", package)
    monkeypatch.setitem(sys.modules, "fraud_agents.graph", graph)
    return graph


async def test_investigations_and_the_baseline_get_root_spans(spans, fake_graph, monkeypatch):
    from sec_mcp_agent.agent.agent import Agent

    monkeypatch.setattr(Agent, "ask", Agent.ask)  # restored after the test
    instrument_run.patch_roots()
    result = await fake_graph.Investigator().investigate("tx-9")
    assert result.approved
    assert await fake_graph.single_agent() == "baseline"
    names = {s.name: s for s in spans.get_finished_spans()}
    assert set(names) == {"graph.investigate", "single_agent.investigate"}
    attrs = names["graph.investigate"].attributes
    assert attrs["transaction_id"] == "tx-9" and attrs["graph.verdict"] == "fraud"


def test_main_runs_the_script_with_its_own_arguments_and_flushes(tmp_path, monkeypatch):
    script = tmp_path / "project" / "scripts" / "run_eval.py"
    script.parent.mkdir(parents=True)
    out = tmp_path / "argv.txt"
    script.write_text(f"import sys\nopen({str(out)!r}, 'w').write(' '.join(sys.argv[1:]))\n")
    calls = []

    class Provider:
        def force_flush(self):
            calls.append("flush")

        def shutdown(self):
            calls.append("shutdown")

    def setup(service, jsonl=None, otlp=False):
        calls.append((service, jsonl, otlp))
        return Provider()

    monkeypatch.setattr(instrument_run, "setup_tracing", setup)
    for name in ("instrument_mcp", "patch_llm", "patch_roots"):
        monkeypatch.setattr(instrument_run, name, lambda: None)
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "instrument_run",
            "--service",
            "svc",
            "--otlp",
            str(script),
            "--",
            "--model",
            "qwen2.5:3b",
        ],
    )
    instrument_run.main()
    assert out.read_text() == "--model qwen2.5:3b"
    assert calls == [("svc", None, True), "flush", "shutdown"]
