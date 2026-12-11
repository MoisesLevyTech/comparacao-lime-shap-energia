# Base, metodologia e resultados preditivos

A base Appliances Energy Prediction (Candanedo, 2017, DOI 10.24432/C5VC8G) contém 19.735 registros em intervalos de 10 minutos, de janeiro a maio de 2016. O alvo foi o consumo de eletrodomésticos (Appliances, em Wh). Foram utilizados consumo de iluminação, temperaturas e umidades internas, seis variáveis meteorológicas externas e três atributos derivados da data (hora fracionária, dia da semana e indicador de fim de semana). A modelagem usou 28 preditores. Foram excluídas as variáveis aleatórias rv1 e rv2.

A divisão cronológica produziu 13.814 registros de treino, 2.960 de validação e 2.961 de teste. Os quatro estimadores foram ajustados no treino com os parâmetros padrão do scikit-learn 1.8.0, semente 42 nos modelos estocásticos e uma tarefa paralela no Random Forest. Não houve busca de hiperparâmetros. A avaliação foi feita separadamente em validação e teste. A tabela mostra os resultados do teste.

| Modelo | MAE (Wh) | RMSE (Wh) | R² |
|---|---:|---:|---:|
| Random Forest | 189.26 | 221.71 | -4.9524 |
| Gradient Boosting | 245.72 | 292.04 | -9.3280 |
| Regressão Linear | 59.60 | 88.64 | 0.0484 |
| Árvore de Decisão | 177.88 | 256.91 | -6.9928 |

Os limites obtidos pelos tercis do alvo no teste foram 60 Wh e 80 Wh. Valores nas fronteiras foram mantidos no intervalo inferior. Dez registros por faixa foram sorteados sem reposição com semente 42 e seus identificadores foram fixados para os dois explicadores.

A instância do estudo de caso tem ID original 17125, alvo 80 Wh e média dos erros absolutos de RF e GB de 433.50 Wh. A escolha usou apenas as previsões, antes de examinar explicações.

Ambiente registrado em resultados/metricas/configuracao.json. Os tempos exportados são os desta execução de modelagem. A medição de custo de LIME e SHAP segue o protocolo da equipe no Colab.
