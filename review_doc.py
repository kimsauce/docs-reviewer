import sys
import anthropic

client = anthropic.Anthropic()

TOOLS = [{
    "name": "report_issues",
    "description": "Report style guide violations found in the document.",
    "input_schema": {
        "type": "object",
        "properties": {
            "issues": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "quote": {"type": "string"},
                        "rule": {"type": "string"},
                        "suggested_fix": {"type": "string"},
                    },
                    "required": ["quote", "rule", "suggested_fix"],
                },
            }
        },
        "required": ["issues"],
    },
}]


def review(doc_path, style_guide_path="style_guide.md"):
    style_guide = open(style_guide_path).read()
    doc = open(doc_path).read()

    system = (
        "You review technical documentation against the style guide below. "
        "Only flag real violations. Quote the offending text exactly. "
        "Always respond by calling the report_issues tool, even if there are no issues "
        "(call it with an empty issues list in that case).\n\n"
        + style_guide
    )

    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=2048,
        system=system,
        tools=TOOLS,
        tool_choice={"type": "auto"},
        messages=[{"role": "user", "content": doc}],
    )

    for block in response.content:
        if block.type == "tool_use":
            issues = block.input["issues"]
            if not issues:
                print("No style guide violations found.")
            for issue in issues:
                print(f'- "{issue["quote"]}" -> {issue["suggested_fix"]} ({issue["rule"]})')


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 review_doc.py <path-to-doc.md>")
        sys.exit(1)
    review(sys.argv[1])
