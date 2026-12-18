---
name: principle-show-the-shape
description: Use when asked to show the shape of a proposed change before implementation. Make the decision visible with a call site, schema, layout or interaction.
---

# Show the Shape

Start where someone uses the change. Show the smallest example that exposes the important decision. Keep it inline when practical.

| Decision | Show |
| --- | --- |
| API | A realistic caller, including an error or retry if that changes the signature |
| Data | A compact table or relationship diagram with keys and ownership |
| UI | A sketch or mockup of the relevant state and what happens on tap |
| Architecture | A folder tree or the path of one concrete request through the system |
| Bug fix | The failing sequence and the same sequence after the proposed fix |

For example, when proposing an upload API, show `let id = try await uploads.send(photo)` and explain what happens if the user taps retry. The answer determines whether the caller needs to supply an ID.

Recommend one design. When the user wants visual alternatives, vary the actual interaction or layout and keep the sample content constant. Ask for approval and pause. A question or a requested revision keeps the design open. Once the user approves the shape, proceed without asking twice.
