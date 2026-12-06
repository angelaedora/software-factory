# Software Factory

A summary and Cursor setup guide for building a software factory: a repo agents can work in, with guardrails, self-verification, and human approval gates.

Based on Eric Zakariasson's AI Engineer talk [Building your own software factory](https://www.youtube.com/watch?v=rnDm57Py54A).

## What's in this repo

- `software-factory.html` — a single, self-contained page with a BPMN-style swimlane diagram. Download the file and open it in a browser. GitHub Pages is not enabled, because this repository is private.
- `software-factory.bpmn` — the same flow as BPMN 2.0 XML. Open it in [bpmn.io](https://bpmn.io/) or Camunda Modeler.
- `guide.md` — the markdown version of the guide.
- `starter/` — example factory files (`AGENTS.md`, hooks, rules, skills, subagents, Bugbot and CLI config). Copy them into a project and adapt them.

## Untested and unverified

The starter files are untested. They are examples, not a drop-in factory.

These items are marked unverified in the guide:

- the `.cursor/commands/` path
- the continual-learning plugin
- the Write tool's `tool_input` shape
- whether a slash skill expands inside `agent -p`
- computer use on self-hosted workers
- cost per run
