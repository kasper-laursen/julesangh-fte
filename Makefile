PYTHON ?= python

.PHONY: all pdf scores verify package
all: pdf

pdf:
	$(PYTHON) src/build_book.py

scores: pdf

verify: pdf
	$(PYTHON) src/verify_build.py

package: pdf
	$(PYTHON) src/verify_build.py
	$(PYTHON) src/build_book.py --package-only
