# Jewish Histories · Community Atlas

[Public atlas](https://nochilton.github.io/jewish-community-atlas/) · [Development](https://github.com/NoChilton/jewish-community-atlas/tree/develop) · [Design standards](design-system/standards.txt) · [Release procedure](docs/releases.md)

V30.1 organizes development while retaining the approved public edition. This repository is public. Keep private notes, correspondence, credentials and unpublished personal records outside Git.

## Start here

Use Python 3.10+, Node.js 18+ and Make. No package installation or network access is needed for the build.

```sh
git switch develop
git pull --ff-only
git switch -c feature/short-description
make check
```

Open the generated files locally. The root index.html is the last approved release.

| Location | Responsibility |
|---|---|
| src/atlas.html | Application template including the existing rendering logic and supplementary editorial annotations |
| data/atlas.json | Core profiles, chronology, coordinates, bibliography and studies |
| assets/ | Compressed historical geography and vector land path |
| studies/v30/ | Experimental interface changes and 15 paired comparisons |
| design-system/ | [Typography, graphics, code and governance](docs/design-system.md) |
| tests/ | Rendered source checks, data checks and comparison tests |
| dist/index.html | Standalone candidate built from src, data and assets |
| Atlas-V30.html and Atlas-V30-Comparison.html | Generated design studies |
| Atlas-Design-System.html and Atlas-System-Preview.html | Generated design manual and preview |

Run `make parity` to verify the candidate exactly matches the approved snapshot. Run `make package` for a portable build. The V30 experiments stay separate from the release path until approved changes are incorporated into source. Build products except the approved snapshot are ignored by Git.

## V31 map study

Open Atlas-V31.html after `make check`. Choose a study, then use the V30 and V31 buttons to compare the same map position. The baseline includes the shared design system. The study is isolated from the approved snapshot.

For the optional side-by-side Atlas-V31-Comparison.html, run `make maps` with @napi-rs/canvas 0.1.100 available to Node and Arial and Georgia installed. This also compares labels across 47 regional panels at three widths. See [review coverage](docs/v31.md).
