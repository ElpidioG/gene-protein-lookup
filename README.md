# Gene & Protein Lookup

Type a gene name (for example BRCA1 or TP53) and get a summary card pulled live from public databases.

**Status:** in progress · Level 3 · Real data and public APIs · Project 7 of my [bioinformatics portfolio](https://github.com/ElpidioG?tab=repositories)

**Live demo:** coming soon

## Features

- [ ] Gene info and sequences from NCBI via Biopython `Entrez` (E-utilities)
- [ ] Protein function, length and organism from the UniProt REST API
- [ ] Cached results for fast repeat searches
- [ ] Clear handling of not-found genes, network errors and rate limits

## Tech stack

- Python 3
- Streamlit
- Biopython
- requests
- pandas
- pytest

**Concepts:** REST APIs, JSON, caching, error handling

## Run locally

```bash
git clone https://github.com/ElpidioG/gene-protein-lookup.git
cd gene-protein-lookup
pip install -r requirements.txt
streamlit run app.py
```

Run the tests with `pytest`.

## Project structure

```
gene-protein-lookup/
├── app.py              # Streamlit app
├── data/               # sample input files
├── tests/              # pytest tests
├── requirements.txt
└── README.md
```

## What I learned

_To be written when the project is finished._

## Author

**Elpidio Marquez** · [Portfolio](https://elpidiomarquez.com/) · [LinkedIn](https://www.linkedin.com/in/elpidio-guillermo-marquez-166bb3241/) · [GitHub](https://github.com/ElpidioG)
