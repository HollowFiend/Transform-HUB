"""
Visualization / introspection helpers.

Purpose:
- Print a simple "graph" view of how pipelines connect sources, canonical, and targets.
- Make it easy to see "what maps to what" without reading code.
"""
from rich.console import Console
from rich.table import Table

def print_graph(registry):
    console = Console()
    table = Table(title="Transform-HUB Pipelines")

    table.add_column("Pipeline")
    table.add_column("Source")
    table.add_column("To Canonical")
    table.add_column("From Canonical")
    table.add_column("Target")

    for name, p in sorted(registry._pipelines.items()):
        table.add_row(name, p.source, p.to_canonical, p.from_canonical, p.target)

    console.print(table)
