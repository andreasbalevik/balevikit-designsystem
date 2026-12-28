.PHONY: pending research screenshots build serve check release

# Deterministic half of the trigger: which enabled sites lack analysis?
pending:
	python3 scripts/check.py

# Agent half: prints the exact prompt to paste into the coding agent.
research:
	@echo 'Paste into your agent:'
	@echo '"$$x-design-patterns-research Arbeid fra research/ i Balevikit. Kjør scripts/check.py, følg LOOP.md steg 1-6: analyser alle PENDING/STALE/NOSHOT sider, tell på nytt per patterns.yml inn i recipe.md, revider prinsipper ved behov, kjør make release og fyll status.json. Når utgivelsen er verifisert, spør om den også skal overføres til Balevikit."'

build:
	hugo

serve:
	hugo server --bind 127.0.0.1 --port 1314

check: pending build
	python3 scripts/test_release.py
	ruby scripts/recount.rb
	python3 scripts/audit_variation.py

# Freeze current analysis as a published version (agent fills status.json after).
release:
	python3 scripts/release.py

# Frozen visual evidence: front + up to 4 nav subpages per enabled site,
# desktop+mobile full-page. Rejects consent via Avvis, never Godta.
# Flags: --slug <slug> for one site, --subpages-only to skip re-capturing fronts.
screenshots:
	cd scripts/screenshots && node capture.mjs
