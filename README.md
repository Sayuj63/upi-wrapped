<div align="center">
  <img src="docs/brand/logo.webp" width="260" alt="UPI Wrapped logo">

  <h1>UPI Wrapped 2026 — GPay &amp; Google Pay Wrapped for India</h1>
  <p><strong>Your money. Your people. Your story.</strong></p>
  <p>Generate your own UPI payment year in review — a Spotify Wrapped-inspired money recap for India 🇮🇳</p>

  <a href="#quick-start"><img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-9076FF?style=flat-square&logo=python&logoColor=white"></a>
  <a href="#install-as-an-agent-skill"><img alt="Agent Skill" src="https://img.shields.io/badge/Agent_Skill-Claude_%2F_ChatGPT-FFB45E?style=flat-square"></a>
  <a href="#privacy-by-design"><img alt="Offline HTML" src="https://img.shields.io/badge/Offline-HTML-DFFF52?style=flat-square&labelColor=222222"></a>
  <a href="https://github.com/Sayuj63/upi-wrapped/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Sayuj63/upi-wrapped?style=flat-square&color=FF92BC"></a>
  <a href="https://github.com/Sayuj63/upi-wrapped/actions/workflows/demo-screenshots.yml"><img alt="Screenshot workflow" src="https://github.com/Sayuj63/upi-wrapped/actions/workflows/demo-screenshots.yml/badge.svg"></a>

  <p>
    <a href="demo/index.html"><strong>View demo file</strong></a> ·
    <a href="#quick-start"><strong>Get started</strong></a> ·
    <a href="skills/upi-wrapped/SKILL.md"><strong>Agent Skill</strong></a> ·
    <a href="#privacy-by-design"><strong>Privacy</strong></a>
  </p>
</div>

<p align="center">
  <img src="docs/screenshots/hero.png" width="100%" alt="UPI Wrapped branded hero with actual synthetic-demo browser screenshots">
</p>

> Spotify Wrapped tells you what you listened to. UPI Wrapped tells you where your money moved.

**UPI Wrapped is an independent GPay Wrapped generator and UPI transaction analyzer for India.** Create your 2026 Google Pay Wrapped from a supported transaction statement PDF or normalized UPI CSV. Discover your most frequent payment contacts, top merchants, monthly money movement, biggest transfers and payment habits in an animated year-in-review HTML story. Use the local Python CLI or the reusable Agent Skill for Claude Code, ChatGPT and Codex. No bank login, API key or server is required for local processing.

**Every screenshot below is captured from the running demo using fictional transactions.** No real user's statement, contact names or transaction amounts are published.

## See the experience

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/cover.png" alt="Actual demo: opening chapter"><br><strong>01 · Money in motion</strong><br>Full-screen animated storytelling.</td>
    <td width="50%"><img src="docs/screenshots/monthly.png" alt="GPay Wrapped monthly UPI transaction analysis — fictional demo"><br><strong>04 · Your money seasons</strong><br>Compare monthly incoming and outgoing payments.</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/people.png" alt="UPI Wrapped top payment contacts leaderboard — fictional demo"><br><strong>07 · Who got the money?</strong><br>Personal payment leaderboards.</td>
    <td width="50%"><img src="docs/screenshots/explorer.png" alt="Actual demo: searchable contact explorer"><br><strong>17 · Every connection</strong><br>Filter and sort contacts, totals and net flows.</td>
  </tr>
</table>

<p align="center"><img src="docs/screenshots/mobile.png" width="245" alt="Actual demo on a mobile viewport"></p>
<p align="center"><strong>Mobile-ready.</strong> Swipe through your payment story or use your keyboard on desktop.</p>

To try it, [download the synthetic demo HTML](https://raw.githubusercontent.com/Sayuj63/upi-wrapped/main/demo/index.html) and open it locally in a browser. GitHub's file viewer shows the source, not a live application.

## What you get

| Your money story | Your payment connections |
| --- | --- |
| 18 interactive chapters | Top outgoing and incoming contacts |
| Money movement and monthly patterns | Merchant rankings and net payment flows |
| Peak payment hour, tiny payments and streaks | Biggest individual transfers |
| Fullscreen, autoplay and swipe navigation | Searchable, sortable contact explorer |
| Downloadable privacy-friendly recap PNG | Configurable aliases and self-transfers |

Built with exact integer-paise accounting, PDF row-count validation, header reconciliation when available and reduced-motion support.

## How it works

```mermaid
flowchart LR
 A["GPay PDF / CSV"] --> B["Local parser"]
 B --> C["Reconcile & classify"]
 C --> D["Offline HTML story"]
 D --> E["Private Wrapped"]
 D --> F["Privacy-friendly PNG"]
```

No live banking integration is required. Unknown contacts remain unclassified until you provide a mapping.

## Quick start

Python 3.10+ is required. CSV uses the standard library; PDF needs PyMuPDF.

```bash
git clone https://github.com/Sayuj63/upi-wrapped.git
cd upi-wrapped
python -m venv .venv
source .venv/bin/activate # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python skills/upi-wrapped/scripts/wrap.py /path/to/statement.pdf -o my-wrapped.private.html
```

Open `my-wrapped.private.html` in your browser. Keep it private.

Try a fictional dataset first:

```bash
python demo/generate.py
python skills/upi-wrapped/scripts/wrap.py demo/synthetic.csv --config demo/synthetic-config.json --demo -o demo/index.html
```

See the [input format reference](skills/upi-wrapped/references/input-format.md) for supported CSV columns, alias mapping and contact classification.

## Install as an Agent Skill

The portable skill lives in [`skills/upi-wrapped/`](skills/upi-wrapped/). It includes `SKILL.md`, a Python parser, HTML story template and input reference.

| Platform | Installation |
| --- | --- |
| Claude Code | Copy the skill folder into `~/.claude/skills/upi-wrapped/` |
| Codex | Copy it into `~/.agents/skills/upi-wrapped/` or the supported project skill directory |
| Claude / ChatGPT | Zip the skill folder and upload it through a supported Skills interface, where available |

See [Claude Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) and [OpenAI Skills](https://developers.openai.com/plugins/concepts/skills). Availability varies by product and workspace.

> Use UPI Wrapped on my attached GPay statement. Generate the interactive HTML, reconcile the totals, and keep unknown contacts unclassified.

## Privacy by design

The CLI processes the file locally. Generated HTML contains aggregated financial details, contact names and selected dates and must remain private. It contains no external scripts, trackers, bank-login flow or runtime network calls. The share card hides names and monetary amounts, but displays transaction count. Review it before sharing. Using an AI-hosted skill may involve sending your source file to that service; check its privacy settings. Public contributions must use synthetic data only.

## Scope and limitations

Supports the tested English text-based Google Pay PDF layout and a normalized CSV. Other payment apps (PhonePe, Paytm, BHIM) can be used only after verified CSV normalization, not by direct PDF import. Display names may represent people or merchants; classify manually. Missing or discrepant rows require investigation. Money moved is not necessarily money spent or income. No debt, creditworthiness, or tax conclusions are inferred.

Independent project inspired by annual recap storytelling; not affiliated with Spotify, Google Pay, NPCI or any bank. The project has its own independent visual identity. Not financial or tax advice.

## Frequently asked questions

### How do I get my UPI Wrapped or Google Pay Wrapped for 2026?

Export a supported Google Pay transaction statement PDF for your chosen dates, then run the local generator using the quick-start instructions above. It creates an interactive HTML recap you can open in your browser, including a six-month or full-year recap depending on your statement period.

### Is this the official GPay Wrapped?

No. This is an independent developer project inspired by Spotify Wrapped, not an official Google Pay or NPCI service.

### Can I generate my UPI spending recap without uploading my bank statement to a website?

Yes. The Python CLI reads supported statements locally and generates an offline HTML file. Total outgoing payments are not necessarily personal spending; transfers and other payment purposes need separate classification. Keep the personalized HTML private.

### Can I use UPI Wrapped with Claude Code, ChatGPT or Codex?

Yes, where the Agent Skills feature is supported. Install the reusable skill folder or use the local CLI independently.

### Does UPI Wrapped support PhonePe, Paytm or BHIM?

Only through verified conversion to the documented CSV format. Direct PDF parsing currently targets the supported Google Pay statement layout.

## Developer notes

```bash
python -m unittest discover -s tests
```

The [screenshot workflow](.github/workflows/demo-screenshots.yml) captures actual synthetic demo screens with Chromium. Brand and screenshot assets are stored in `docs/brand/` and `docs/screenshots/`. Public contributions must never contain private payment data.

<div align="center">
  <img src="docs/brand/logo.webp" width="180" alt="UPI Wrapped">
  <p><strong>Made for India's UPI generation.</strong></p>
  <p>If you like the project, <a href="https://github.com/Sayuj63/upi-wrapped">star it on GitHub</a>.</p>
</div>

