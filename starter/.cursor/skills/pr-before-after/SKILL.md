---
name: pr-before-after
description: Write short Before and After Mermaid diagrams for a pull request description so a reviewer sees how the structure changed.
---
# Before/After diagrams for a PR

Reviewers should see the shape of a change before reading the diff.

1. Pick one diagram type for both:
   - `flowchart` for control flow or data flow
   - `sequenceDiagram` for calls between components or services
   - `classDiagram` for types, modules and ownership
2. Draw only what the change touches plus one hop of context. Keep each diagram to about 15 nodes.
3. Use the same node names and layout in Before and After so the difference is visible.
4. Mark changed or new nodes in After, for example `style NewThing fill:#fde,stroke:#c48`.
5. For a brand-new component with no prior structure, write `No Before: new` under the Before heading instead of an empty diagram.
6. Put each diagram in a ```mermaid fence under the `## Before` and `## After` headings of `.github/pull_request_template.md`. GitHub renders Mermaid in PR descriptions.
7. Check the diagram parses: no unbalanced quotes or brackets in labels; quote labels that contain punctuation.
