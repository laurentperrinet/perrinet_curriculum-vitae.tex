default: pdf 
all: pdf
SRC = perrinet_curriculum-vitae
pdf: $(SRC)-full_fr.pdf $(SRC)-full_en.pdf $(SRC)-short_en.pdf $(SRC)-short_fr.pdf perrinet_publications_fr.pdf perrinet_publications_en.pdf

LATEXMK = latexmk -pdf -pdflatex=lualatex
BIB = LaurentPerrinet_publications.bib LaurentPerrinet_talks.bib

# the generic rule below only depends on the .tex file: declare the .bib files
# these documents cite, otherwise editing a reference never triggers a rebuild
$(SRC)-full_fr.pdf $(SRC)-full_en.pdf $(SRC)-short_en.pdf $(SRC)-short_fr.pdf perrinet_publications_fr.pdf perrinet_publications_en.pdf: $(BIB)

push: pdf $(BIB)
	git commit -m "Build website" -a ; git push

%.pdf: %.tex
	$(LATEXMK) $<

# cleaning macro
clean:
	rm -f *.dvi *.fls *.ilg *.ind *.idx *.bcf *.run.xml *.dvi *.ps *.out *.log *.aux *.bbl *.blg  *.fdb_latexmk *.snm *.nav *.toc *.info *.synctex.gz* *.bbl-SAVE-ERROR

touch:
	touch *.tex

# --- Base de données : exports JSON/CSV (scripts/export.py) ---
VENV = .venv
PY = $(VENV)/bin/python

venv:
	python3 -m venv $(VENV)
	$(PY) -m pip install --upgrade pip
	$(PY) -m pip install -r requirements.txt

export:
	@test -x $(PY) || { echo "Venv absent — lance d'abord : make venv"; exit 1; }
	$(PY) scripts/export.py

.PHONY: default all pdf push clean touch venv export
