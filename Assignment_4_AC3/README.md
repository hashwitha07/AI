# Assignment 4 – AC-3 and Graph Coloring of Telangana Districts

## Aim
Color all 33 districts using CSP, AC-3, backtracking and MRV so adjacent districts have different colors.

## Method
Download district boundaries, normalize names, construct edges from shared boundary segments, enforce arc consistency and solve using backtracking with MRV.

## Results from the original notebook
- Districts: 33
- Adjacency constraints: 77
- Colors used: 4
- Conflicts: 0
- Tests passed: 10/10

## Run
```bash
pip install -r requirements.txt
python app.py
```
Internet access is required for boundary data. The script omits the preliminary obsolete 10-district download and saves outputs automatically. The notebook is unchanged. Included figures and CSV tables are extracted from saved notebook outputs; the full geographic pipeline has not been rerun for this package.

## Visualizations
![District coloring](outputs/district_coloring.png)
![Adjacency graph](outputs/adjacency_graph.png)
![Color distribution](outputs/color_distribution.png)

The saved adjacency table was truncated in the notebook display, so it is not bundled as CSV; running app.py regenerates the complete table.
