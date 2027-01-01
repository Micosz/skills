# HTML report
One self-contained file, text in Thai (`lang="th"`), architecture terms in English. Only scripts: Tailwind + Mermaid CDN.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Architecture review for {{repo name}}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "loose" });
    </script>
    <style>
      /* small custom layer for things Tailwind doesn't cover cleanly:
         dashed seam lines, hand-drawn-feeling arrow heads, etc. */
      .seam { stroke-dasharray: 4 4; }
      .leak { stroke: #dc2626; }
      .deep { background: linear-gradient(135deg, #0f172a, #1e293b); }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>...</header>
      <section id="candidates" class="space-y-10">...</section>
      <section id="top-recommendation">...</section>
    </main>
  </body>
</html>
```

**Header**: repo, date, legend (solid box = module, dashed = seam, red arrow = leakage, thick dark box = deep module). No intro.

**Card** (`<article>`): title naming the deepening; badges: strength (Strong emerald, Worth exploring amber, Speculative slate) + dependency (`in-process`, `local-substitutable`, `ports & adapters`, `mock`); files in mono; **before/after diagrams side by side**; problem 1 sentence; solution 1 sentence; wins max 6 words each, in glossary terms ("locality: bugs concentrate in one module"), not "cleaner code"; ADR note in amber. Diagram needs a paragraph = redraw it.

**Diagrams**, vary them:
- Mermaid: dependencies, call flow, sequences. Wrap in a card, color leaks:
```html
<div class="rounded-lg border border-slate-200 bg-white p-4">
  <pre class="mermaid">
    flowchart LR
      A[OrderHandler] --> B[OrderValidator]
      B --> C[OrderRepo]
      C -.leak.-> D[PricingClient]
      classDef leak stroke:#dc2626,stroke-width:2px;
      class C,D leak
  </pre>
</div>
```
- Boxes + SVG arrows: one thick deep module with grey internals
- Cross-section: thin layers -> one thick band
- Mass: interface vs implementation rectangles, shallow -> deep
- Call-graph collapse: nested boxes -> one box, inner calls faded

**Style**: editorial, whitespace, one accent + red leaks + amber warnings, diagrams ~320px tall, labels `text-xs uppercase tracking-wider`.
**Top recommendation**: larger card, name, one-sentence why, anchor link.
**Words**: exactly module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality. Never component/service/unit, API/signature, boundary, layer/wrapper. Short, no hedging.
