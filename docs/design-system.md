# Jewish Histories design system

Open Atlas-Design-System.html in a browser to read the illustrated standards. Open Atlas-System-Preview.html to inspect the system applied to the V30 studies. Both work from local files with JavaScript. Atlas-V30.html is the unchanged input.

## Build

Use Python 3.10 or later, Node.js 18 or later and make. No third-party packages are required. Run make check from the project root. The Makefile lists the exact command sequence for environments without Make. Run make package to include the current files in a portable archive.

## Source and integration

- design-system/source.txt selects the generated study input. Edit studies/v30 or create a successor under studies. The compiler detects the known V30 hooks. Adapt the bridge and tests in the same change if those hooks move.
- design-system/tokens.json defines named raw values, meaning, component assignments, geometry and type. design-system/standards.txt is the editorial and design specification. Its @ markers insert live examples from guide.py.
- design-system/atlas.css and design-system/atlas.js are generated for reuse. Load the CSS after legacy styles and the classic script before any graphic calls. The compiler embeds both so the preview works offline.
- Use an at container and classes such as at-question, at-prose, at-caption, at-grid, at-map, at-aside, at-primary and at-figure. Use an HTML heading matching document structure. For new styles reference --at-text, --at-surface, --at-action, --at-series-a, --at-s16 or another named token. The type variables for action and source have a -type suffix.
- AtlasGraphics.key('forced') returns a labeled SVG key. AtlasGraphics.draw(ctx,'forced',x1,y1,x2,y2) draws the equivalent straight path. Existing curved maps use AtlasGraphics.route(key) for dash and color. AtlasGraphics.font('place',true) supplies the compact canvas font. AtlasGraphics.domain(-2,2) returns a normalized scale that rejects year zero.
- design-system/legacy.json counts prior literal paint, CSS type and canvas font expressions. It is a regression boundary, not an accessibility certificate. It detects increases in covered literal counts. It cannot detect every selector change, inline style, generated color or mark collision.
- Exceptions are JSON objects with literal, owner, reason, view and until fields. Use an ISO date. Exceptions expire. Never waive a historical misrepresentation. Retire obsolete exceptions and reduce the inventory when migrating.
- See AGENTS.md and design-system/REVIEW.md for the release procedure. The rules apply in this workspace. Copy the package into a separate checkout to use the same build there.
