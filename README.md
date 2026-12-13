# Comparação Crítica de LIME e SHAP na Previsão do Consumo de Energia Elétrica

Repositório do projeto desenvolvido na disciplina **PGENE587 — Inteligência Artificial Explicável (XAI)**, do Programa de Pós-Graduação em Engenharia Elétrica (PPGEE) da Universidade Federal do Amazonas (UFAM), sob orientação do **Prof. Dr. Raoni Lourenço**.

## Equipe e responsabilidades

- **Moisés dos Santos Levy** — Coordenação, Metodologia e Análise: organização do projeto, protocolo experimental, avaliação de fidelidade, integração dos resultados, redação de metodologia, discussão e conclusões e organização do repositório.
- **Dawesley da Costa Mota (Dallas Mota)** — Base de Dados e Modelos de Previsão: documentação e análise exploratória da base, pré-processamento, divisão cronológica e treinamento e avaliação dos modelos preditivos.
- **Rebecca Oliveira Lopes** — Explicações e Avaliação Experimental: compatibilidade com LIME e SHAP, experimentos de estabilidade, sensibilidade, *deletion curve*, complexidade, custo computacional e organização de tabelas, gráficos e materiais para relatório e apresentação.

*Todos os integrantes participaram da revisão metodológica, da interpretação dos resultados e da preparação conjunta do relatório e da apresentação.*

## 1. Sobre o projeto

Este projeto apresenta uma comparação crítica e experimental entre **LIME** (*Local Interpretable Model-agnostic Explanations*) e **SHAP** (*SHapley Additive exPlanations*) aplicada à previsão do consumo de energia elétrica. São avaliados modelos preditivos de diferentes complexidades e aspectos relacionados à confiabilidade prática das explicações locais.

A pesquisa investiga a estabilidade e a consistência das explicações diante de relações não lineares, correlações entre variáveis ambientais e estrutura temporal dos dados. Também verifica se modelos de maior complexidade apresentam ganhos preditivos que justifiquem o uso de técnicas de explicabilidade pós-hoc em comparação com referências preditivas mais simples.

### Pergunta de pesquisa

Em que condições LIME e SHAP produzem explicações locais estáveis e consistentes para modelos de previsão do consumo de energia elétrica, e como essas propriedades se comportam diante de diferentes configurações de explicabilidade?

## 2. Base de dados e pré-processamento

Utiliza-se a base pública **Appliances Energy Prediction**, disponibilizada no UCI Machine Learning Repository e descrita por Candanedo et al. (2017), contendo **19.735 observações** registradas em intervalos de 10 minutos ao longo de aproximadamente 4,5 meses.

- **Variável-alvo:** `Appliances` (consumo energético de eletrodomésticos em Wh).
- **Preditores:** `lights`, medições de temperatura interna (`T1`–`T9`), medições de umidade interna (`RH_1`–`RH_9`), variáveis meteorológicas externas (`T_out`, `Press_mm_hg`, `RH_out`, `Windspeed`, `Visibility`, `Tdewpoint`) e atributos temporais derivados de `date` (`hora`, `dia_semana`, `fim_de_semana`), totalizando 28 preditores.
- **Atributos excluídos:** `rv1` e `rv2` (variáveis aleatórias de teste).
- **Divisão temporal:** separação cronológica em **70% treinamento** (13.814 observações), **15% validação** (2.960) e **15% teste** (2.961), respeitando a ordem temporal para evitar vazamento de dados (*data leakage*).

## 3. Objetivos

- Documentar e preparar a base **Appliances Energy Prediction** com divisão cronológica e controle de vazamento de dados.
- Treinar e comparar quatro modelos de regressão: **Regressão Linear**, **Árvore de Decisão**, **Random Forest** e **Gradient Boosting**, avaliados por **MAE**, **RMSE** e **R²**.
- Gerar explicações locais com **LIME** e **SHAP** sobre as mesmas 30 instâncias de teste nos modelos selecionados (**Random Forest** e **Gradient Boosting**, com 100 estimadores e semente 42), mantendo Regressão Linear e Árvore de Decisão como referências preditivas.
- Avaliar a **fidelidade local** (R² local no LIME) e a **aditividade** (erro de aditividade no SHAP), a **estabilidade** em 30 execuções controladas (similaridade de Jaccard no Top-5 e correlação de Spearman), a remoção progressiva de atributos (*deletion curve*) comparada a controles aleatórios e a **complexidade e o custo computacional** (atributos necessários para atingir 80% da atribuição absoluta e tempo de execução).
- Documentar os resultados, as limitações, os requisitos de auditoria e governança e as conclusões em relatório científico (formato IEEE, 6 a 8 páginas) e apresentação/pôster.

## 4. Metodologia experimental

O projeto foi desenvolvido em Python, utilizando Google Colab e/ou VS Code, com versionamento no GitHub, seguindo o fluxo abaixo:

1. **Obtenção e análise exploratória dos dados:** inspeção da base *Appliances Energy Prediction*, distribuições, valores ausentes, correlações (especialmente entre sensores térmicos e de umidade) e estrutura temporal.
2. **Pré-processamento e divisão cronológica:** remoção de `rv1` e `rv2`, criação de atributos temporais e divisão cronológica 70% / 15% / 15%, sem utilização de informações futuras no treinamento.
3. **Modelagem preditiva:** treinamento e avaliação de *Regressão Linear*, *Árvore de Decisão*, *Random Forest* e *Gradient Boosting*, utilizando MAE, RMSE e R².
4. **Geração de explicações locais:** aplicação de LIME (5.000 amostras perturbadas, 28 atributos, discretização por quartis e largura de kernel $0{,}75\sqrt{28} \approx 3{,}9686$) e SHAP (`TreeExplainer`, `feature_perturbation="interventional"`, `model_output="raw"`, background de 200 observações nas configurações fixa e variável) nas 30 instâncias selecionadas, com sementes de 42 a 71.
5. **Avaliação quantitativa das explicações:** cálculo do ajuste local do modelo substituto pelo R² local do LIME; avaliação da propriedade de aditividade do SHAP pelo erro de aditividade; estabilidade em 30 execuções (Jaccard Top-5 e Spearman); *deletion curve* com 30 controles aleatórios por instância; complexidade (80% da contribuição absoluta) e tempo computacional, descartando a primeira repetição como aquecimento.
6. **Síntese, discussão e entregas:** geração de tabelas e gráficos, análise crítica das limitações (incluindo correlação entre variáveis, instâncias fora da faixa térmica de treinamento e ausência de inferência causal direta) e elaboração do relatório IEEE e da apresentação.

## 5. Fundamentação científica

O trabalho *Fooling LIME and SHAP: Adversarial Attacks on Post hoc Explanation Methods*, de Slack e colaboradores (2020), fundamenta a discussão crítica sobre a confiabilidade e a vulnerabilidade de explicações pós-hoc.

O artigo é utilizado como base conceitual sobre os riscos de confiar acriticamente em explicações locais. **O projeto não reproduz o ataque adversarial dos autores**, concentrando-se na comparação experimental de LIME e SHAP na previsão do consumo de energia elétrica, em conjunto com as referências originais do LIME (Ribeiro et al., 2016), do SHAP (Lundberg e Lee, 2017) e da base de dados (Candanedo et al., 2017).

## 6. Estrutura do repositório

A estrutura principal do repositório está organizada da seguinte forma:

- `dados/` — dados e materiais utilizados na etapa de modelagem e preparação da base.
- `modelos/` — modelos preditivos e arquivos associados à configuração e à rastreabilidade.
- `notebooks/` — notebooks do Google Colab/Jupyter para análise, pré-processamento, modelagem e execução do pipeline integrado de explicabilidade, incluindo `06_explicabilidade_lime_shap.ipynb`.
- `resultados/xai/` — tabelas, arquivos CSV, configurações, métricas, gráficos e artefatos consolidados dos experimentos de LIME e SHAP.
- `requirements_modelagem.txt` — arquivo de dependências Python utilizado na etapa de modelagem.

## 7. Tecnologias utilizadas

- **Python 3.10+** como requisito geral do projeto; ambiente de execução XAI registrado em Python 3.13.18.
- **Scikit-learn** (1.8.0) para modelagem preditiva e métricas de regressão (MAE, RMSE e R²).
- **LIME** (0.2.0.1) e **SHAP** (0.54.1) para geração e análise de explicações locais.
- **NumPy** (2.4.6), **pandas**, **SciPy** e **Matplotlib** para manipulação de dados, métricas, análises estatísticas e visualização.
- **Git** e **GitHub** para controle de versão e integração da equipe.
- **Google Colab** e **VS Code** como ambientes de desenvolvimento e execução.

## 8. Cronograma de marcos

- **Proposta revisada:** submetida e autorizada para prosseguimento dos experimentos.
- **Aula 17 — Linha de base:** realização do pré-processamento da base, treinamento dos modelos e desenvolvimento do protótipo inicial de explicações.
- **Aula 30 — Projeto final:** conclusão dos experimentos, elaboração do relatório final em formato IEEE (6 a 8 páginas), organização do código reproduzível e preparação da apresentação do projeto.

## 9. Situação atual e resultados consolidados

O projeto foi concluído, com os experimentos preditivos e explicativos, as análises de estabilidade, concordância, remoção de atributos, complexidade, custo computacional, diagnóstico térmico e estudo de caso da instância `17125` consolidados no relatório final em formato IEEE.

Foram geradas **5.400 explicações locais**, distribuídas em 1.800 explicações LIME e 3.600 explicações SHAP. Os resultados e as análises foram organizados e conferidos com base nos arquivos CSV de saída armazenados em `resultados/xai/`.

Entre os principais resultados, observou-se que:

- **H1 não foi sustentada** pelos resultados experimentais.
- **H2 foi sustentada para SHAP com background variável**, mas não para LIME.
- **H3 e H4 não foram sustentadas**.
- Os modelos avaliados apresentaram MAE superior ao baseline constante, indicando que a maior complexidade dos modelos não resultou, neste experimento, em melhor desempenho preditivo que essa referência simples.

As conclusões devem ser interpretadas considerando as limitações da base, a estrutura temporal e as condições específicas de execução dos experimentos.

## 10. Notebook integrado, resultados XAI e reprodutibilidade

O pipeline experimental de explicabilidade está consolidado no notebook integrado em `notebooks/`, estruturado em blocos sequenciais: carregamento e verificação de integridade dos modelos e dados, seleção das 30 instâncias, execução de LIME e SHAP em 30 repetições, cálculo de métricas de fidelidade, estabilidade, concordância, remoção de atributos, complexidade e custo, e exportação dos artefatos.

As saídas consolidadas e auditadas estão organizadas em `resultados/xai/`:

- **Configuração e rastreabilidade:** arquivos JSON com sementes (42–71), parâmetros de LIME e SHAP, versões de bibliotecas e hashes SHA-256 dos modelos (`RF` e `GB`).
- **Métricas de fidelidade e aditividade:** registros de R² local (LIME) e erro de aditividade $E_{\text{add}}$ (SHAP fixo e variável), incluindo verificação do valor-base e do resíduo no RF.
- **Estabilidade e concordância:** comparações pareadas (435 pares por instância; 13.050 por modelo), com índice de Jaccard no Top-5 e correlação de Spearman intramétodo e intermétodos.
- **Remoção progressiva de atributos (*deletion curve*):** curvas e áreas normalizadas de $\Delta\text{MAE}_k$ e análises de sensibilidade para $k = 0,\dots,28$, frente a 30 ordens aleatórias por instância (`areas_agregadas.csv` e curvas consolidadas).
- **Complexidade, importância global e tempo:** contagem de atributos para 80% da atribuição absoluta, frequência no Top-5 (`frequencia_top5_global.csv`), estudo de caso (`17125`) e tempos de criação, explicação e execução total, descartando a primeira repetição como aquecimento.
- **Diagnóstico térmico:** verificação das 30 instâncias em relação aos limites mínimo e máximo do conjunto de treinamento (`diagnostico_termico_instancias.csv` e `diagnostico_termico_atributos.csv`).

### Como reproduzir os experimentos

1. Acesse o repositório e utilize a branch `main` após a integração da entrega de explicabilidade (XAI). O commit `d834b2d` corresponde à base de modelagem desenvolvida por Dallas e não contém, isoladamente, o notebook e os resultados XAI adicionados posteriormente.
2. Abra o notebook integrado `notebooks/06_explicabilidade_lime_shap.ipynb` no Google Colab ou em um ambiente Jupyter compatível.
3. Instale as dependências necessárias, incluindo **LIME 0.2.0.1** e **SHAP 0.54.1**, além das demais bibliotecas utilizadas nos experimentos. Consulte `requirements_modelagem.txt` para as dependências da etapa de modelagem.
4. Disponibilize os dados e os modelos nos diretórios `dados/` e `modelos/`, respectivamente, conforme os caminhos esperados pelo notebook.
5. Execute as células do notebook sequencialmente, desde a verificação de integridade até a geração dos resultados.
6. Consulte os arquivos CSV e demais artefatos exportados em `resultados/xai/` para verificar as métricas e os resultados consolidados.

**Limitação de reprodutibilidade:** os resultados apresentados foram obtidos em uma sessão de execução registrada e conferidos a partir dos arquivos CSV gerados. O notebook não foi reexecutado integralmente, do início ao fim, em uma sessão limpa e independente. Portanto, a reprodução completa em ambiente novo permanece como uma verificação pendente.

### Nota de reprodutibilidade e uso de IA

Os resultados apresentados foram conferidos diretamente a partir dos arquivos CSV de saída armazenados em `resultados/xai/`. O **ChatGPT (OpenAI)** foi utilizado como ferramenta de apoio durante o desenvolvimento do trabalho, especialmente na revisão textual, organização de ideias e esclarecimento de aspectos técnicos. A metodologia, a implementação, a execução dos experimentos, a análise e a validação dos resultados foram conduzidas e verificadas pelos autores, que assumem responsabilidade pelo conteúdo, pelas referências e pela versão final apresentada.
