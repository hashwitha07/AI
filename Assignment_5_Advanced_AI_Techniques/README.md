# Assignment 5 – Advanced AI Techniques

## Modules
- Parts A–D: Tic-Tac-Toe using Minimax, Alpha-Beta, heuristic Alpha-Beta and MCTS.
- Part F: Travel planner using a local knowledge base, W3C Wine Ontology and Wikidata.
- Part G: NetworkX and RDFLib knowledge graphs, SPARQL and Turtle export.
- Part H: Bayesian network inference with pgmpy.

## Run
```bash
pip install -r requirements.txt
python app.py
```
The scripts are sequential sections of the original notebook and share variables through app.py; they are not independent entry points. Internet access is needed for ontology and Wikidata retrieval. The local travel costs are illustrative, not live prices.

## Files and limitations
The original notebook is retained unchanged. Search_Theory.md contains its markdown sections. outputs/ contains saved notebook plots and text results; running app.py generates additional plots and CSV tables. Later knowledge graph and Bayesian cells have no saved outputs in the supplied notebook. The full pipeline has not been executed in this packaging step. Python syntax was checked. The duplicate Bayesian test cell was omitted from the script only. Notebook numbering skips Part E. Wikidata first-match lookup can return incorrect entities (the saved Goa result is unrelated); verify external matches before using them. No external dataset is bundled; the travel knowledge base is embedded in the code.
