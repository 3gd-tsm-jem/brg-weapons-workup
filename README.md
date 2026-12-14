# BRG weapons workup

A repeatable process, plus a small script, for sourcing the weapons used at a battle: origin, acquisition, transfer dates and cited evidence of presence at that battle. Built for security cooperation grant research.

## What is here
- `PROCESS.md`: the method, source-credibility order and hard rules. Start here.
- `templates/BRIEF_TEMPLATE.md`: fill in per battle; every research agent reads it.
- `templates/agent_prompt.md`: one-line prompt per research agent (one agent per side/domain).
- `schema/item.schema.json`: JSON format each agent writes.
- `examples/example_items.json`: a made-up sample entry showing the format.
- `build_docx.py`: turns `<battle>/research/*.json` into a .docx.

## Quick start
    pip install -r requirements.txt
    mkdir -p mybattle/research
    # fill templates/BRIEF_TEMPLATE.md, save as mybattle/research/BRIEF.md
    # run research agents (any LLM with web access) -> mybattle/research/1_*.json ...
    python build_docx.py mybattle "Battle name: weapons inventory" out.docx

## For a website
The research step needs an LLM with web search and page-reading tools, so a site would hold the form (paragraph in, docx out) and call a model API with the brief and prompts. Do not let the model cite pages it has not opened; the `verified` flag exists to enforce that. Keep API keys server-side.

## Caveats
Output is a research aid, not a record. Check transfer facts against the primary documents before a grant submission.

## How to cite
Taiwan Security Monitor. *BRG Weapons Workup: Method and Tools*. 2026. GitHub repository (add URL once published).

Code: MIT. Method documents (PROCESS.md, templates): CC BY 4.0.

## Requesting a workup
Open an issue using the "Weapons workup request" template. Requests are run for TSM analysts (repo collaborators); issues from anyone else are ignored. Issues and results are public, and the finished .docx is posted as a link on the issue, so do not put personal information in a request.
