.PHONY: check build package parity
check: build
	node tests/verify.cjs
	node tests/cartography.cjs
	node tests/check_review.cjs
	node design-system/verify.cjs
	python3 design-system/regression.py
	python3 tests/validate.py
build:
	python3 src/build.py
	python3 studies/v30/build.py
	python3 studies/v30/present.py
	python3 design-system/build.py
	python3 studies/v31/build.py
parity: check
	cmp index.html dist/index.html
package: check
	python3 design-system/package.py

.PHONY: maps
maps: check
	node studies/v31/render.cjs
	python3 studies/v31/review.py
