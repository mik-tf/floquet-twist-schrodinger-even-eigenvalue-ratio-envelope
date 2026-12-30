PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := floquet-twist-schrodinger-even-eigenvalue-ratio-envelope.pdf

.PHONY: all check figures pdf lean sums verify-sums clean

all: check figures pdf

check: results/verify.txt results/boundary_scan.txt

results/verify.txt: code/verify.py
	@mkdir -p results
	$(PYTHON) -B $< > $@
	@tail -n 1 $@

results/boundary_scan.txt: code/boundary_scan.py code/verify.py
	@mkdir -p results
	$(PYTHON) -B $< > $@
	@tail -n 1 $@

figures:
	$(PYTHON) -B figures/make_figures.py
	$(PYTHON) -B intro/figures/make_figures.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md $(wildcard figures/*.png)
	$(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md $(wildcard intro/figures/*.png)
	cd intro && $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

lean:
	cd lean && lake exe cache get && lake build && lake env lean AxiomsCheck.lean && lake env leanchecker FloquetTwist.Core

sums:
	find README.md paper.md $(PAPER_PDF) intro code figures lean/FloquetTwist lean/FloquetTwist.lean lean/AxiomsCheck.lean lean/Challenge.lean lean/lakefile.lean lean/lean-toolchain lean/lake-manifest.json results PROVENANCE.md CITATION.cff LICENSE LICENSE-paper.md Makefile -maxdepth 2 -type f ! -name SHA256SUMS ! -name '*.pyc' | LC_ALL=C sort | xargs sha256sum > results/SHA256SUMS

verify-sums:
	sha256sum -c --quiet results/SHA256SUMS

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
