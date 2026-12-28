.PHONY: check research research-check research-serve theme-build theme-test visual-test principles-sync pilot-test

check: research-check theme-test theme-build
	python3 research/scripts/check_designsystem.py exampleSite/public/patterns/oppgaver/index.html

research:
	$(MAKE) -C research research pending

research-check:
	$(MAKE) -C research check

research-serve:
	$(MAKE) -C research serve

theme-build:
	cd exampleSite && npm run build

theme-test:
	cd exampleSite && python3 tests/build.py

visual-test: theme-build
	node exampleSite/tests/visual.cjs

principles-sync:
	python3 research/scripts/check_designsystem.py --sync-principles

pilot-test:
	cd research && ruby experiments/v7/build.rb && node experiments/v7/verify.cjs

# Both Hugo builds of exampleSite write the same build statistics.
.NOTPARALLEL:
