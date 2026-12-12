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


## Diagnóstico posterior à avaliação inicial

O baseline constante usa a mediana de `Appliances` no treino (60 Wh) para prever todos os registros. A comparação foi acrescentada após a avaliação inicial dos quatro modelos como análise diagnóstica. O protocolo original não previa o baseline como critério. RF e GB foram mantidos conforme a decisão da equipe.

| Modelo | Partição | MAE (Wh) | RMSE (Wh) | R² | Erro médio com sinal (Wh) |
|---|---|---:|---:|---:|---:|
| Regressão Linear | Validação | 55,50 | 87,24 | 0,1054 | 17,93 |
| Árvore de Decisão | Validação | 80,46 | 149,76 | -1,6359 | 31,92 |
| Random Forest | Validação | 74,36 | 110,28 | -0,4294 | 45,61 |
| Gradient Boosting | Validação | 73,70 | 117,00 | -0,6088 | 39,32 |
| Baseline constante (60 Wh) | Validação | 42,60 | 98,11 | -0,1313 | -33,42 |
| Regressão Linear | Teste | 59,60 | 88,64 | 0,0484 | 21,09 |
| Árvore de Decisão | Teste | 177,88 | 256,91 | -6,9928 | 153,59 |
| Random Forest | Teste | 189,26 | 221,71 | -4,9524 | 182,00 |
| Gradient Boosting | Teste | 245,72 | 292,04 | -9,3280 | 238,75 |
| Baseline constante (60 Wh) | Teste | 43,26 | 98,09 | -0,1651 | -36,93 |

O baseline teve MAE menor que os quatro modelos na validação (42,60 Wh) e no teste (43,26 Wh). O erro com sinal é a média de previsão menos valor observado. No teste, os valores positivos de RF e GB indicam superestimação média. Essa medida permite compensação entre erros positivos e negativos. As métricas detalhadas estão em `resultados/metricas/modelos_com_baseline_diagnostico.csv`.

## Reprodução do diagnóstico no Colab

1. Abra `notebooks/Diagnostico_RF_GB_Colab.ipynb` pelo menu de upload do Google Colab.
2. Carregue o arquivo original `Entrega_Dallas_XAI.zip` no painel **Arquivos** da sessão, no diretório de trabalho do notebook.
3. Execute as células na ordem. A primeira prepara as dependências e extrai os arquivos. As seguintes carregam RF e GB, conferem as previsões originais e calculam o diagnóstico.
4. Confira o comparativo impresso e exporte a pasta `saidas/`. Se o ambiente solicitar reinício após a instalação, reinicie a sessão Python antes de importar as bibliotecas.

O notebook completo foi executado em um diretório limpo no ambiente de trabalho, com as versões originais da entrega. O notebook contém essas saídas. A reprodução no serviço Google Colab está pendente de sessão autenticada.

## Integridade dos modelos

Os arquivos da cópia local conferem byte a byte, via SHA-256, com os arquivos do ZIP original. Durante o diagnóstico eles foram apenas carregados para inferência. A branch remota precisa ser verificada em um checkout com acesso ao repositório.

- `modelos/rf.joblib` — `0c560f3549ee461eda8637244fc1d18bd07793211f640b4ae83deecd590cc506`
- `modelos/gb.joblib` — `b3d5018ead838053596ef427651650bd3a9a66e0e2ff21b52ccf699fd39d0859`

