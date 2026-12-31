.PHONY: check theme-build theme-test

check: theme-test theme-build

theme-build:
	cd exampleSite && npm run build

theme-test:
	cd exampleSite && python3 tests/build.py

# Both Hugo builds of exampleSite write the same build statistics.
.NOTPARALLEL:
