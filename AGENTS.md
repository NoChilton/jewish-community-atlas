# Jewish Diaspora Project

The atlas design system is the default for every new build, refinement and review in this workspace. Read design-system/standards.txt and design-system/tokens.json before changing design or behavior. The user’s latest explicit direction governs.

1. Identify the question, view, corresponding design roles and historical limits. Culture, community and language lead. Treat genetics as a separate evidence layer. Preserve parallel histories, navigation continuity and historical uncertainty.
2. Edit src/atlas.html, data/atlas.json and assets for product work. Keep experimental changes in studies. The design-system/source.txt entry selects a generated study for integration. Never hand-edit build outputs. Read docs/releases.md before release work.
3. Use the semantic roles and component APIs in design-system/components.css and design-system/graphics.js. Extend design-system/bridge.css for existing selectors. Use one definition for each mark across maps, charts, captions and keys. Never silently change the meaning of color, shape, direction, interval or scale.
4. Run make check for every build. Fix failures at source. Never reset legacy.json to make a build pass. Record a narrow exception, its rationale and expiry only when necessary. Version semantic changes in tokens.json and CHANGELOG.md.
5. Run the visual and interaction matrix in design-system/REVIEW.md on affected views. Compare original and proposed views at identical dates and widths. Record anything not tested. Never equate syntax or structural checks with visual acceptance.
6. Preserve the offline build, sources and geographic data during visual work. Review locally before publishing. Respect the user's deployment instructions. This file has no effect on other repositories unless carried over there.
