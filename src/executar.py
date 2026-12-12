"""Execute da raiz da entrega com python src/executar.py."""
import json
from pathlib import Path

for caminho in sorted(Path("notebooks").glob("0[1-5]_*.ipynb")):
    print(caminho.name, flush=True)
    notebook = json.loads(caminho.read_text(encoding="utf-8"))
    ambiente = {}
    for celula in notebook["cells"]:
        if celula["cell_type"] == "code":
            exec(compile("".join(celula["source"]), str(caminho), "exec"), ambiente)
