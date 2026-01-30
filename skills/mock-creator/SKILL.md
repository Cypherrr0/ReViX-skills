---
name: mock-creator
description: Build evidence-grounded mock exam questions with a collector->analyst+aligner->grounder->generator->validator pipeline. Use when creating mock exam question banks or new exam questions from any source materials (json/csv/pdf/docx/md/notes) with topic alignment and grounding.
---

# Mock Creator Skill

Use this skill to generate mock exam questions grounded in evidence while avoiding topic drift.

## Quick Start (Minimum Inputs)

Provide:
- Any past-question material (json/csv/docx/pdf/md/notes). Structured `past_questions.json` is recommended but not required.
- Any source material (pdf/md/docx/html/txt/json). Use whatever you already have.

Produce:
- Outputs can be any format or file naming that fits your workflow. JSON is recommended for repeatability, but not required.

## Pipeline

### 0) Normalize Inputs (Optional)
If you need text extraction, convert PDFs to Markdown using:
```bash
python scripts/parse_pdf_to_md.py input.pdf output.md
```
Dependency: this script requires the `pypdf` Python package.
You can also skip this and use any existing extraction or parsing tool. There is no required toolchain.

### 1) Collector (Topic List)
Read your source materials and output a topic list. Format is flexible; JSON is recommended for consistency.

Example JSON format:
```json
{
  "topics": ["Topic A", "Topic B", "Topic C"]
}
```

Collector rules:
- Only output topics that are explicitly supported by your source materials.
- Merge synonyms into a single canonical topic name.
- Use a consistent naming style across the list (e.g., Title Case, singular nouns).
- Do not invent new topics or add speculative variants.

Normalization contract (must be used later by Analyst):
- Canonicalization: trim whitespace, collapse internal spaces, remove trailing punctuation, case-insensitive match.
- If two items normalize to the same string, keep only one.

### 2) Analyst
Inputs can be any representation of past questions + topic list.

Tasks:
1) Assign topics to each question using **only** the topic list.
2) Align/cluster questions by topic to produce `blueprint`.

Analyst rules:
- **No free-form topics.** Only choose from the provided list (after normalization).
- If no confident match exists, assign an empty list.
- Keep tags consistent across all questions.

Output can be any schema that preserves: per-question topic tags and a topic-level blueprint/cluster view.

### 3) Grounder
Attach evidence for each cluster or question using any source corpus representation.

Behavior:
- Use only the provided source corpus for evidence selection.
- If evidence is insufficient, return an empty evidence set and request better source material (do NOT ask for raw excerpts).
- Keep evidence text and source references together in a format of your choice.

### 4) Generator
Generate new questions using **only** the evidence.

Constraints:
- Keep topic scope and difficulty consistent with the reference questions.
- Do not introduce concepts outside the evidence.
- Prefer varied scenarios instead of trivial numeric changes.

Output format is flexible; keep questions + answers + rationale as needed.

### 5) Validator
Score and verify the generated questions against evidence.

Checks:
- JSON validity
- No answer leakage
- Evidence support and topic alignment
- Difficulty and scope consistency

Output format is flexible; keep pass/fail + issues + confidence.

## Notes
- This skill is input-driven. Prefer structured data when available, but do not require it.
- Keep `SKILL.md` minimal; put long examples or schemas in separate reference files.

## Prompt Templates
Use the prompt templates in `references/`:
- `references/collector.md`
- `references/analyst.md`
- `references/grounder.md`
- `references/generator.md`
- `references/validator.md`

## References
- Example topic list: `references/topic_list.json`
- Example past questions: `references/past_questions_example.json`
- Example parsed docs: `references/parsed_docs_example.json`
