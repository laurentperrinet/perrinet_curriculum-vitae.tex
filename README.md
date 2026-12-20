<a id="top"></a>

# Laurent Perrinet : curriculum vitae

[Français](#francais) · [English](#english)

<a id="francais"></a>

## Français

[→ English version](#english)

Ce dépôt contient les sources LaTeX (compilées avec `lualatex` via `latexmk`) du curriculum vitae et de la liste des publications de Laurent Perrinet, ainsi que les bases bibliographiques associées.

### Documents

Les PDF sont compilés automatiquement par [GitHub Actions](https://github.com/laurentperrinet/perrinet_curriculum-vitae.tex/actions/workflows/build-cv.yml) à chaque push sur `master` (moteur `lualatex`, bibliographies `biblatex`/`biber`, via le `Makefile`), puis publiés par l'action sur la branche [`pdf`](https://github.com/laurentperrinet/perrinet_curriculum-vitae.tex/tree/pdf) du dépôt — d'où le lien direct vers chaque PDF ci-dessous. Les builds restent aussi téléchargeables comme *artifacts* de chaque run du workflow :

| Document | Source LaTeX | PDF |
| --- | --- | --- |
| CV court — français | [perrinet_curriculum-vitae-short_fr.tex](perrinet_curriculum-vitae-short_fr.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_curriculum-vitae-short_fr.pdf) |
| CV court — English | [perrinet_curriculum-vitae-short_en.tex](perrinet_curriculum-vitae-short_en.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_curriculum-vitae-short_en.pdf) |
| CV détaillé — français | [perrinet_curriculum-vitae-full_fr.tex](perrinet_curriculum-vitae-full_fr.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_curriculum-vitae-full_fr.pdf) |
| CV détaillé — English | [perrinet_curriculum-vitae-full_en.tex](perrinet_curriculum-vitae-full_en.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_curriculum-vitae-full_en.pdf) |
| Liste des publications — français | [perrinet_publications_fr.tex](perrinet_publications_fr.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_publications_fr.pdf) |
| Liste des publications — English | [perrinet_publications_en.tex](perrinet_publications_en.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_publications_en.pdf) |

* **Bases bibliographiques** (BibTeX) : [publications](LaurentPerrinet_publications.bib) · [communications](LaurentPerrinet_talks.bib)

### Compilation

`make` construit tous les PDF, `make clean` supprime les fichiers intermédiaires.

Les PDF ne sont pas versionnés sur `master` : l'action les publie sur la branche [`pdf`](https://github.com/laurentperrinet/perrinet_curriculum-vitae.tex/tree/pdf) (voir *Documents* ci-dessus) ; ils restent régénérables localement via `make`.

### Base de données

Ce dépôt sert aussi de base de données académique :

* **`data/profile.yaml`** — identité, positions, diplômes, contrats, encadrements, enseignements, logiciels et biosketchs (brouillon à valider).
* **BibTeX** — publications et communications : la source de vérité, synchronisée avec le site [laurentperrinet.github.io](https://laurentperrinet.github.io/).
* **Exports** — `make venv` puis `make export` génère `exports/{publications,talks,profile}.{json,csv}` pour remplir des formulaires (JSON complet, CSV aplati pour tableurs).

### Biosketch grand public

Laurent Perrinet est un chercheur qui étudie le fonctionnement du cerveau. Il s'intéresse aux mécanismes qui permettent au cerveau d'effectuer des "calculs". Son but est de recréer des réseaux de neurones à grande échelle en utilisant les outils de l’intelligence artificielle.
Cela pourrait notamment aider à mieux comprendre ce qui se passe entre deux battements de paupières : comment le cerveau perçoit une image, la traite et décide d'une action comme bouger les yeux.
Actuellement, Laurent Perrinet mène ses recherches à l'Institut de Neurosciences de la Timone(France), une unité mixte de recherche (CNRS / Aix-Marseille Université).

### Biosketch institutionnel

Laurent Perrinet est chercheur en neurosciences computationnelles, directeur de recherche du CNRS à l'Institut de Neurosciences de la Timone à Marseille. Il s'intéresse à une question fondamentale : comment une information visuelle fragmentée et incertaine, échantillonnée de façon non uniforme par la rétine, devient-elle une perception cohérente puis une décision d'action, comme une saccade qui pointe vers un objet recherché ?
La clé est de comprendre ces processus comme prédictifs : la rétinotopie fovéale permet d'anticiper où et quoi regarder tout en guidant les saccades, et cette prédiction s'appuie sur les connexions récurrentes du cortex visuel primaire. Il en propose une implémentation physique sous forme de réseaux de neurones impulsionnels, avec des gains énergétiques de plusieurs centaines de fois par rapport aux méthodes analogiques classiques. Ce principe s'étend à la prévision de séries temporelles et aux textures dynamiques naturelles, et ouvre des pistes pour une intelligence artificielle plus sobre et plus robuste.

[↑ Haut de page](#top)

<a id="english"></a>

## English

[→ Version française](#francais)

This repository holds the LaTeX sources (built with `lualatex` through `latexmk`) of Laurent Perrinet's curriculum vitae and publication list, together with the underlying bibliographic databases.

### Documents

The PDFs are built automatically by [GitHub Actions](https://github.com/laurentperrinet/perrinet_curriculum-vitae.tex/actions/workflows/build-cv.yml) on every push to `master` (`lualatex` engine, `biblatex`/`biber` bibliographies, through the `Makefile`), then published by the action on the [`pdf`](https://github.com/laurentperrinet/perrinet_curriculum-vitae.tex/tree/pdf) branch of the repository — hence the direct link to each PDF below. Builds also remain downloadable as *artifacts* of each workflow run:

| Document | LaTeX source | PDF |
| --- | --- | --- |
| Short CV — English | [perrinet_curriculum-vitae-short_en.tex](perrinet_curriculum-vitae-short_en.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_curriculum-vitae-short_en.pdf) |
| Short CV — français | [perrinet_curriculum-vitae-short_fr.tex](perrinet_curriculum-vitae-short_fr.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_curriculum-vitae-short_fr.pdf) |
| Detailed CV — English | [perrinet_curriculum-vitae-full_en.tex](perrinet_curriculum-vitae-full_en.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_curriculum-vitae-full_en.pdf) |
| Detailed CV — français | [perrinet_curriculum-vitae-full_fr.tex](perrinet_curriculum-vitae-full_fr.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_curriculum-vitae-full_fr.pdf) |
| Publication list — English | [perrinet_publications_en.tex](perrinet_publications_en.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_publications_en.pdf) |
| Publication list — français | [perrinet_publications_fr.tex](perrinet_publications_fr.tex) | [PDF](https://laurentperrinet.github.io/perrinet_curriculum-vitae.tex/perrinet_publications_fr.pdf) |

* **Bibliographic databases** (BibTeX): [publications](LaurentPerrinet_publications.bib) · [talks](LaurentPerrinet_talks.bib)

### Building

`make` builds all the PDF files, `make clean` removes the intermediate files.

The PDFs are not versioned on `master`: the action publishes them on the [`pdf`](https://github.com/laurentperrinet/perrinet_curriculum-vitae.tex/tree/pdf) branch (see *Documents* above); they remain regenerable locally via `make`.

### Database

This repository doubles as an academic database:

* **`data/profile.yaml`** — identity, positions, degrees, grants, supervision, teaching, software and biosketches (draft, to be validated).
* **BibTeX** — publications and talks: the source of truth, synced with the [laurentperrinet.github.io](https://laurentperrinet.github.io/) site.
* **Exports** — `make venv` then `make export` generates `exports/{publications,talks,profile}.{json,csv}` for filling forms (full JSON, flattened CSV for spreadsheets).

### General-audience biosketch

Laurent Perrinet is a researcher who studies how the brain performs ‘calculations’. His aim is to recreate large-scale neural networks using artificial intelligence tools. In particular, this could lead to a better understanding of what happens between two eye blinks: how the brain perceives an image, processes it and decides on an action such as moving the eyes. Laurent Perrinet is currently conducting his research at the Institut de Neurosciences de la Timone (France), a joint research unit (CNRS / Aix-Marseille University).

### Institutional biosketch

Laurent Perrinet is a computational neuroscientist at the CNRS, research director at the Institut de Neurosciences de la Timone in Marseille. He addresses a fundamental question: how does fragmentary and uncertain visual information, sampled non-uniformly by the retina, become a coherent percept and then an action decision, such as a saccade pointing towards a sought object?
The key is to understand these processes as predictive: foveal retinotopy makes it possible to anticipate where and what to look at while guiding saccades, and this prediction relies on the recurrent connections of the primary visual cortex. He proposes a physical implementation of it as spiking neural networks, with energy gains of several hundred times compared with classical analogue methods. This principle extends to time-series forecasting and to natural dynamic textures, and opens the way to a more frugal and more robust artificial intelligence.

[↑ Top of page](#top)