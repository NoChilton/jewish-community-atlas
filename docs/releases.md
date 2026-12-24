# Working and publishing

## Branches

- Start feature branches from develop. Keep reviewed development in develop. Review a pull request there before integration.
- Keep main as approved source with its release index.html. Only an approved release changes this file.
- GitHub Pages currently builds from gh-pages. Keep this branch limited to public output. Never merge the development tree directly into it.
- Library holds dated review copies and portable packages. Preserve originals. Save a new milestone with the source commit and checksums when appropriate.

## Review

1. Run make check in a clean checkout. Check dist/SHA256SUMS and compare the generated output with the baseline. Use make parity when the intended change is infrastructure only.
2. Apply design-system/REVIEW.md to affected views. Record evidence, missing browser checks and changes in historical interpretation. Keep changes to data identifiable. Some supplemental content still lives in the template.
3. Merge the reviewed feature to develop. For release, port only accepted treatments into src. Verify the comparison generator still applies without double-inserting changes. The root toolbar and review controls must never enter dist.
4. On a release branch from develop run make check, then copy dist/index.html to index.html and run make parity. Submit that reviewed snapshot to main. Publishing requires an explicit release decision.

## Publication after approval

Use a separate clean worktree of gh-pages. Copy only the approved index.html from main. Compare the bytes against main and capture the previous gh-pages commit. Commit and push normally without force. Verify the Pages job and public entry points, including saved community links. If the job fails or the approved snapshot regresses, restore the previous index.html in a new commit on gh-pages. Keep the original commit history.

The pre-consolidation release is f40645e9b2b1cfdfd641ce2cd133a9eb5797f334. The V30.1 change itself requires no Pages publication.
