# draw.io
mxfile > diagram > mxGraphModel > root, with mxCell `id="0"` and `id="1" parent="0"`. Unique ids. Vertex: mxGeometry with position + size. Edge: `source`, `target`, `<mxGeometry relative="1" as="geometry"/>`. Escape XML in labels.
Main path left to right; external systems and network groups separate; orthogonal edges; protocol/data on edges when useful. Editing: keep other pages and ids.
Check: parse the XML; every parent and edge end exists; render to spot overlaps and lines through text: `drawio -x -f png -o preview.png diagram.drawio`. Only XML checked: say so.
