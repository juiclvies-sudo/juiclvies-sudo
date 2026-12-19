"""Remove the language pie chart from the 3D contribution graph.

github-profile-3d-contrib has no setting to hide the pie in the full graph,
so this deletes its group (drawn at translate(40, 520)) after each run.
"""
import re
import sys

path = sys.argv[1]
svg = open(path, encoding="utf-8").read()
start = svg.find('<g transform="translate(40, 520)">')
if start == -1:
    print("language pie not found, nothing to remove")
    sys.exit(0)
depth = 0
for m in re.finditer(r"<g\b[^>]*?(/?)>|</g>", svg[start:]):
    if m.group(0) == "</g>":
        depth -= 1
    elif m.group(1) != "/":
        depth += 1
    if depth == 0:
        end = start + m.end()
        break
else:
    sys.exit("unbalanced <g> tags, leaving the file unchanged")
open(path, "w", encoding="utf-8").write(svg[:start] + svg[end:])
print("removed language pie")
