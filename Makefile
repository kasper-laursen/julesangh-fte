PYTHON ?= python

.PHONY: all pdf scores lyrics audition verify package
all: pdf

pdf:
	$(PYTHON) src/build_book.py

scores: pdf

lyrics:
	$(PYTHON) src/generate_song_pages.py

audition: pdf

verify: pdf
	$(PYTHON) src/verify_build.py

package: pdf
	$(PYTHON) src/verify_build.py
	$(PYTHON) src/build_book.py --package-only
