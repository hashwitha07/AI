from pathlib import Path
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BASE = Path(__file__).resolve().parent
os.chdir(BASE)
(BASE / "outputs").mkdir(exist_ok=True)
count = 0
def save_plot(*args, **kwargs):
    global count
    count += 1
    plt.savefig(BASE / "outputs" / f"generated_plot_{count:02d}.png", bbox_inches="tight")
    plt.close()
plt.show = save_plot
def display(value):
    print(value)
    if hasattr(value, "to_csv"):
        global table_count
        table_count += 1
        value.to_csv(BASE / "outputs" / f"generated_table_{table_count:02d}.csv", index=False)
table_count = 0
if __name__ == "__main__":
    for name in ["adversarial_search.py", "travel_planner.py", "knowledge_graph.py", "bayesian_network.py", "test_summary.py"]:
        exec(compile((BASE / name).read_text(encoding="utf-8"), name, "exec"), globals())
