# Information Retrieval Practice

A hands-on collection of Python modules that implement the core building blocks of an Information Retrieval (IR) system, from a classic inverted index and Boolean search to TF-IDF, BM25 and modern neural retrieval (bi-encoders, cross-encoders, FAISS).

The project has two parts:

1. **Classical IR pipeline** (`main.py` and its helper modules): written from scratch with the standard library only.
2. **Neural / hybrid retrieval experiments** (`ann.py`, `encod.py`, `lol.py`): standalone scripts that use third-party libraries.

## Project structure

```
IR_project/
├── data/                        # Sample corpus (d1.txt, d2.txt, d3.txt)
├── main.py                      # Entry point: runs the classical pipeline on data/*.txt
├── tokenizer.py                 # Lowercase + regex word tokenizer
├── inverted_index.py            # Build an inverted index and look up a word
├── boolean_search.py            # AND / OR / NOT using Python sets
├── merge_algorithm.py           # AND / OR / NOT using the two-pointer merge on sorted postings
├── query_parser.py              # Parses "term OPERATOR term" queries
├── term_frequency.py            # Raw, normalized and logarithmic TF
├── document_frequency.py        # DF per term
├── inverse_document_frequency.py# IDF = log10(N / df)
├── tfidf.py                     # TF-IDF weights
├── ranker.py                    # Ranks documents for a single term by TF-IDF
├── document_length.py           # Document lengths and average length (avgdl)
├── bm25.py                      # BM25 IDF and saturating TF components
├── lol.py                       # Query expansion with a synonym dictionary
├── encod.py                     # Sparse + dense + cross-encoder + hybrid retrieval demo
└── ann.py                       # Semantic search with FAISS (approximate nearest neighbour style index)
```

## Modules

### Classical pipeline

| Module | Description |
| --- | --- |
| `tokenizer.py` | `tokenize(text)` lowercases text and extracts words with `\b\w+\b`. |
| `inverted_index.py` | `build_inverted_index(tokenized_documents)` maps each term to a sorted list of doc IDs; `search(word, index)` returns a term's postings. |
| `boolean_search.py` | `and_search`, `or_search`, `not_search` implemented with set operations. |
| `merge_algorithm.py` | `intersect`, `union`, `difference` implemented with the linear-time merge of sorted postings lists. |
| `query_parser.py` | `process_query("machine AND ai", index)` supports `AND`, `OR`, `NOT` between two terms. |
| `term_frequency.py` | `calculate_raw_tf`, `calc_norm_tf` (count / doc length), `calc_log_tf` (1 + log10(count)). |
| `document_frequency.py` | `calculate_df(index)` gives the number of documents containing each term. |
| `inverse_document_frequency.py` | `calc_idf(index, N)` returns `log10(N / df)` per term. |
| `tfidf.py` | `calculate_tfidf(tf, idf)` returns TF x IDF per document and term. |
| `ranker.py` | `rank_documents(term, tfidf)` returns `(doc_id, score)` pairs sorted by descending score. |
| `document_length.py` | `calculate_document_length` and `calculate_avg_length` (needed for BM25 length normalization). |
| `bm25.py` | `bm25_idf(df, N)` = `ln((N - df + 0.5) / (df + 0.5) + 1)` and `bm25_tf(tf, k1=1.5)` = `tf(k1+1)/(tf+k1)`. |

### Neural / experimental scripts

| Script | Description |
| --- | --- |
| `ann.py` | Encodes a small set of travel-policy sentences with `all-MiniLM-L6-v2`, indexes them in a FAISS `IndexFlatL2` and prints the top-3 nearest documents for a query. |
| `encod.py` | Full retrieval stack on a small music/literature knowledge base: BM25 (sparse), bi-encoder cosine similarity (dense), cross-encoder re-ranking (`ms-marco-MiniLM-L-6-v2`) and a hybrid that merges sparse and dense candidates before re-ranking. |
| `lol.py` | Simple query expansion: expands acronyms (SLA, KYC, HR) into their long forms using a synonym dictionary. |

## Getting started

### Prerequisites

- Python 3.9+
- `pip`

### Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1

# Needed only for the neural scripts (ann.py, encod.py)
pip install numpy sentence-transformers rank-bm25 faiss-cpu
```

The classical pipeline (`main.py`) needs no third-party packages.

### Run

```powershell
# Classical pipeline: inverted index, DF, IDF, TF-IDF, document lengths, BM25 TF curve
python main.py

# Neural retrieval demos (first run downloads the models)
python ann.py
python encod.py

# Query expansion demo
python lol.py
```

`main.py` reads every `data/*.txt` file (the file name without extension is the document ID), then prints the inverted index, document frequencies, IDF, TF-IDF weights, document lengths with the average length, and a table showing BM25 TF saturation.

To search interactively, uncomment the relevant blocks in `main.py`, for example the `while True` loop that calls `process_query`, which accepts queries such as:

```
machine AND learning
ai OR healthcare
ai NOT zanax
```

## Sample data

The `data/` folder contains three tiny text files (`d1.txt`, `d2.txt`, `d3.txt`). Add more `.txt` files to this folder to extend the corpus.

## Known issues

- `inverted_index.py`: the `return dict(inverted_index)` statement is indented inside the `for` loop, so only the first term's postings are sorted before returning. Dedent it to fix.
- `main.py`: the loop `for tf in [1, 2, 5, ...]` at the end shadows the `tf` variable that holds the term frequencies.
- `boolean_search.py`: `not_search` accepts an `all_docs` argument that is unused.
- `ann.py` and `encod.py` contain mis-encoded characters (e.g. `â‚¹`, `â€œ`) in their text strings, caused by a file-encoding mismatch.

## Concepts covered

Tokenization, inverted index, Boolean retrieval, postings merge, term frequency variants, TF-IDF, BM25, query expansion, dense embeddings, vector search with FAISS, cross-encoder re-ranking, hybrid retrieval.
