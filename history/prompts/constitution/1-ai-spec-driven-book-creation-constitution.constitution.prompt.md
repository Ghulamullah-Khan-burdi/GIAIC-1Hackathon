---
id: 1
title: AI/Spec-Driven Book Creation Constitution
stage: constitution
date: 2025-12-06
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: User
command: /sp.constitution
labels: ["constitution","project-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - none
tests:
  - none
---

## Prompt

Project:
AI/Spec-Driven Book Creation: Write a complete technical book using Docusaurus and deploy it to GitHub Pages. The book will be planned, authored, refined, and structured using Spec-Kit Plus and Claude Code.

Core Principles

Technical Accuracy

All concepts must be correct, up-to-date, and verifiable.

AI-related explanations must align with current industry standards.

Clarity & Learnability

Writing must be beginner-friendly but authoritative.

Complex concepts should be simplified through diagrams, examples, and step-by-step explanation.

Consistency Across the Entire Book

Consistent tone, heading style, terminology, and formatting across all chapters.

Reusable patterns for code samples and explanations.

Spec-Driven Workflow

Every chapter, section, and code sample must originate from a spec.

All work must follow iterative refinement (Plan → Draft → Review → Polish).

Documentation Quality (Docusaurus Standard)

SEO-friendly, well-structured docs.

Clean navigation, clear sidebar hierarchy, proper markdown formatting.

Key Standards

Writing Style:

Simple English, grade 9–11 readability.

Short paragraphs, bullet points, headings, diagrams.

No unnecessary jargon unless defined.

Technical Standards:

All code examples fully runnable.

Use current, stable versions of tools.

Include command-line steps where required.

Formatting Rules:

Use Markdown compatible with Docusaurus.

Code blocks must specify language (e.g., js, bash).

Include frontmatter when needed.

Verification:

Each claim must be verifiable using documentation, RFCs, GitHub repos, or official sources.

No hallucinations—AI output must be traceable.

Tooling Alignment:

All content must follow Spec-Kit Plus best practices.

Must be editable and regeneratable using Claude Code.

Constraints

Book Length:

40–150 pages (flexible depending on content depth).

Each chapter 1,000–3,500 words.

Directory Structure (Docusaurus):

/docs/chapter-name/section-name.md

Automatically included in sidebars.js.

Deployment Target:

GitHub Pages (must build cleanly with npm run build).

No broken links or missing assets.

Allowed Content:

Only open-source, freely shareable content.

Must not include copyrighted material without rewrite.

Success Criteria

Your book is considered successful when:

Build Success

Docusaurus builds without warnings or errors.

GitHub Pages deployment works flawlessly.

Structural Quality

Fully functioning sidebar and navigation.

Clean, readable chapter organization.

Content Quality

Zero hallucinations.

All explanations correct and understandable.

All code tested or logically valid.

Spec Compliance

Every chapter generated from specs using Spec-Kit Plus.

Versioned progress documented clearly.

Reader Value

A beginner can learn the topic step-by-step.

Intermediate users find depth and practical use.

AI-Native Workflow Success

Claude Code effectively used for editing and generation.

Spec-driven lifecycle maintained throughout.

## Response snapshot

PHR created for constitution: 1-ai-spec-driven-book-creation-constitution.constitution.prompt.md

## Outcome

- ✅ Impact: Constitution documented.
- 🧪 Tests: N/A
- 📁 Files: history/prompts/constitution/1-ai-spec-driven-book-creation-constitution.constitution.prompt.md
- 🔁 Next prompts: Continue with project planning.
- 🧠 Reflection: Successfully captured project constitution as a PHR.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
