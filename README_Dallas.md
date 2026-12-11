# PGENE587 — Entrega de Dallas Mota

## Para Rebecca

- Os modelos treinados estão em `modelos/rf.joblib` e `modelos/gb.joblib`.
- Use a lista `atributos_em_ordem` de `resultados/metricas/configuracao.json` para selecionar e ordenar as colunas. Identificador, data, alvo e faixa ficam fora das entradas dos estimadores.
- Use `dados/treino.csv` como fonte do treino para LIME e dos backgrounds de SHAP. As medianas calculadas exclusivamente no treino estão em `dados/medianas_treino.csv`.
- As 30 linhas fixas estão em `dados/instancias_30.csv`. A comparação de previsões e erros, alinhada pelo identificador original, está em `resultados/previsoes/rf_gb_instancias_30.csv`.
- `resultados/previsoes/estudo_de_caso.csv` identifica a linha com maior média dos erros absolutos de RF e GB, selecionada antes das explicações.
- Confira as versões registradas antes de carregar os arquivos Joblib. Use o código para reproduzir os estimadores se precisar trabalhar em outro ambiente. Carregue apenas arquivos Joblib de origem confiável.

```python
import json
import joblib
import pandas as pd

with open("resultados/metricas/configuracao.json", encoding="utf-8") as arquivo:
    atributos = json.load(arquivo)["atributos_em_ordem"]

X_treino = pd.read_csv("dados/treino.csv")[atributos]
X_30 = pd.read_csv("dados/instancias_30.csv")[atributos]
rf = joblib.load("modelos/rf.joblib")
gb = joblib.load("modelos/gb.joblib")
previsoes_rf = rf.predict(X_30)
previsoes_gb = gb.predict(X_30)
```

## Reprodução

Extraia o ZIP e execute os comandos na raiz da entrega. No Colab, mude o diretório de trabalho para essa raiz antes de executar. Os cinco notebooks também podem ser executados em ordem numérica a partir dessa mesma raiz.

```bash
python -m pip install -r requirements_modelagem.txt
python src/executar.py
```

A modelagem usa os parâmetros padrão do scikit-learn, com semente 42 nos modelos estocásticos e Random Forest em um processo de trabalho. O treino foi feito apenas na primeira partição. Validação e teste foram avaliados separadamente, sem ajuste de hiperparâmetros. O erro assinado é previsão menos consumo real. MAE e RMSE estão em Wh.

O identificador original é a posição da linha no CSV da UCI, iniciando em zero. Os cortes temporais foram truncados para inteiros. Na seleção, os valores iguais aos limites dos tercis foram mantidos na faixa inferior correspondente. A lista dos identificadores sorteados e os tamanhos das populações por faixa foram exportados para reprodução.

## Fonte e licença

Luis Candanedo (2017). Appliances Energy Prediction. UCI Machine Learning Repository. DOI [10.24432/C5VC8G](https://doi.org/10.24432/C5VC8G). Fonte dos dados sob licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). As versões preparadas derivam do CSV oficial e incluem identificador, atributos temporais, exclusão de duas variáveis aleatórias e partições cronológicas.
