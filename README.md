# docs-reviewer

A small script that reviews a Markdown doc against a style guide using the Claude API, returning structured issues instead of free text.

It uses:
- a **system prompt** carrying the style guide rules
- **tool use** (`report_issues`) to force structured JSON-shaped output instead of parsing free text

## Setup

```bash
pip install anthropic
export ANTHROPIC_API_KEY="your-key"
```

## Usage

```bash
python3 review_doc.py path/to/doc.md
```

It reads `style_guide.md` from the current directory and checks `doc.md` against those rules.

## Example output

Run against [`sample_doc.md`](sample_doc.md), which has several planted violations:

```
- "Please configure the collector before you continue." -> Configure the collector before you continue. (3. No "please" in task directives)
- "If the user doesn't see data within 5 minutes" -> If you do not see data within 5 minutes (1. Address the reader as "you" -- never "the user")
- "doesn't" -> do not (4. Spell out negative contractions)
- "whitelist" -> allowlist (10. Use inclusive terms)
- "settings -- this is a common gotcha" -> Rewrite as separate sentences. (7. No em dashes, ever)
- "For e.g. you can" -> For example, you can (5. No abbreviations)
- "master config" -> primary configuration (10. Use inclusive terms)
- "Click here to learn more about Sources." -> Learn more about Sources. (13. Links must use descriptive text)
```

## Style guide

[`style_guide.md`](style_guide.md) encodes 15 rules drawn from the [Sumo Logic documentation style guide](https://www.sumologic.com/help/docs/contributing/style-guide/) and [word list](https://www.sumologic.com/help/docs/contributing/word-list/) -- the most frequently-violated rules rather than the full guide, since short, specific rules work better in a system prompt than a long exhaustive one.
