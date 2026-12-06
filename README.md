# UPI Wrapped 🇮🇳

**Spotify Wrapped tells you what you listened to. UPI Wrapped tells you where your money went.**

Turn a Google Pay (GPay) statement PDF or normalized UPI CSV into a colorful, animated, interactive money story. A reusable Agent Skill for Claude, ChatGPT and Codex, plus a standalone Python CLI. No API key, bank login, or server required for local processing.

[Open the synthetic demo](demo/index.html) · [Agent Skill](skills/upi-wrapped/SKILL.md) · [Privacy & input format](skills/upi-wrapped/references/input-format.md)

> All images and example values are generated from independently fictional demo data. No real person's statement, transaction values, bank identifiers or private contacts are included.

**Preview:** [Open the fictional demo HTML](demo/index.html) (download and open in your browser).

## What you get

- 18 animated chapters: total taps, money movement, monthly patterns, peak hour, small payments, streaks, top outgoing/incoming contacts, most active connections, net flows, biggest individual transfers, merchants, self-transfers, awards, explorer, and finale.
- Searchable and sortable contact explorer; configurable aliases and contact classifications.
- Offline HTML, keyboard and swipe navigation, fullscreen, autoplay, reduced-motion support, and a downloadable recap PNG with no contact names or rupee amounts.
- Exact integer-paise accounting, PDF row-count validation and header reconciliation when available.

## Quick start (local)

Python 3.10+ required. CSV needs no packages; PDF requires PyMuPDF.

```bash
python -m venv .venv
source .venv/bin/activate # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python skills/upi-wrapped/scripts/wrap.py /path/to/statement.pdf -o my-wrapped.private.html
```

Open `my-wrapped.private.html` in your browser. Keep this file private. See the [input reference](skills/upi-wrapped/references/input-format.md) for CSV and optional contact mappings.

Try the fictional demo without a PDF:

```bash
python skills/upi-wrapped/scripts/wrap.py demo/synthetic.csv --config demo/synthetic-config.json --demo -o demo/index.html
```

## Install as an Agent Skill

The reusable folder is `skills/upi-wrapped/`, with its `SKILL.md`, Python script, HTML template and reference. Zip that folder (not the whole repo) for upload in a supported Claude or ChatGPT Skills interface. Availability depends on plan and workspace settings.

For Claude Code, copy the folder to `~/.claude/skills/upi-wrapped/`. For Codex, copy it to `~/.agents/skills/upi-wrapped/` or the equivalent project skill directory. See [Claude Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) and [OpenAI Skills](https://developers.openai.com/plugins/concepts/skills).

Example prompt: **“Use UPI Wrapped on my attached GPay statement. Generate the interactive HTML, reconcile totals, and keep unknown contacts unclassified.”**

## Privacy by design

The CLI processes the file locally. Generated HTML contains aggregated financial details, contact names and selected dates and must remain private. It contains no external scripts, trackers, bank-login flow or runtime network calls. The share card hides names and monetary amounts, but displays transaction count. Review it before sharing. Using an AI-hosted skill may involve sending your source file to that service; check its privacy settings. Public contributions must use synthetic data only.

## Scope and limitations

Supports the tested English text-based Google Pay PDF layout and a normalized CSV. Other payment apps (PhonePe, Paytm, BHIM) can be used only after verified CSV normalization, not by direct PDF import. Display names may represent people or merchants; classify manually. Missing or discrepant rows require investigation. Money moved is not necessarily money spent or income. No debt, creditworthiness, or tax conclusions are inferred.

Independent project inspired by annual recap storytelling; not affiliated with Spotify, Google Pay, NPCI or any bank. No brand logos used. Not financial or tax advice.

## Discoverability

UPI Wrapped 2026 · GPay Wrapped · Google Pay Wrapped · Payment Wrapped · India money recap · Spotify Wrapped-inspired · Personal finance visualization · Year-end spending recap · Agent Skills · Claude Code Skills · ChatGPT Skills · Codex Skills · Offline HTML · Privacy-first · Fintech India
