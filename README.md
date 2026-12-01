# Comparação Crítica de LIME e SHAP na Previsão do Consumo de Energia Elétrica

Repositório do projeto desenvolvido na disciplina **PGENE587 — Inteligência Artificial Explicável (XAI)**, do Programa de Pós-Graduação em Engenharia Elétrica (PPGEE) da Universidade Federal do Amazonas (UFAM), sob orientação do **Prof. Dr. Raoni Lourenço**.

## Equipe e responsabilidades

- **Moisés Levy** — Coordenação, Metodologia e Análise (organização do projeto, protocolo experimental, avaliação de fidelidade, integração dos resultados, redação de metodologia/discussão/conclusões e organização do repositório).
- **Dallas Mota** — Base de Dados e Modelos de Previsão (documentação e análise exploratória da base, pré-processamento, divisão cronológica e treinamento/avaliação dos modelos preditivos).
- **Rebecca Oliveira Lopes** — Explicações e Avaliação Experimental (compatibilidade com LIME e SHAP, experimentos de estabilidade, sensibilidade, *deletion curve*, complexidade/custo e organização de tabelas, gráficos e materiais para relatório e apresentação).

*Todos os integrantes participam da revisão metodológica, da interpretação dos resultados e da preparação conjunta do relatório e da apresentação.*

## 1. Sobre o projeto

Este projeto propõe uma comparação crítica e experimental entre **LIME** (*Local Interpretable Model-agnostic Explanations*) e **SHAP** (*SHapley Additive exPlanations*) aplicada à previsão do consumo de energia elétrica, avaliando modelos preditivos de diferentes complexidades e a confiabilidade prática das explicações locais.

A pesquisa investiga como o comportamento dos explicadores se comporta diante de relações não lineares, correlações entre variáveis ambientais e estrutura temporal, verificando também se modelos mais complexos oferecem ganhos preditivos que justifiquem o uso de explicações pós-hoc em relação a referências mais interpretáveis.

### Pergunta de pesquisa

Em que condições LIME e SHAP produzem explicações locais estáveis e fiéis para modelos de previsão do consumo de energia elétrica, e como essas propriedades variam entre modelos interpretáveis e modelos caixa-preta?

## 2. Base de dados e pré-processamento

Será utilizada a base pública **Appliances Energy Prediction** (UCI Machine Learning Repository / Candanedo et al., 2017), contendo **19.735 observações** registradas em intervalos de 10 minutos ao longo de 4,5 meses.

- **Variável-alvo:** `Appliances` (consumo energético de eletrodomésticos em Wh).
- **Preditores:** `lights`, medições de temperatura interna (`T1`–`T9`), medições de umidade interna (`RH_1`–`RH_9`), variáveis meteorológicas externas (`T_out`, `Press_mm_hg`, `RH_out`, `Windspeed`, `Visibility`, `Tdewpoint`) e atributos temporais derivados de `date`.
- **Atributos excluídos:** `rv1` e `rv2` (variáveis aleatórias de teste).
- **Divisão temporal:** separação cronológica em **70% treinamento**, **15% validação** e **15% teste**, respeitando a ordem temporal para evitar vazamento de dados (*data leakage*).

## 3. Objetivos

- Documentar e preparar a base **Appliances Energy Prediction** com divisão cronológica e controle de vazamento de dados.
- Treinar e comparar quatro modelos de regressão: **Regressão Linear**, **Árvore de Decisão**, **Random Forest** e **Gradient Boosting**, avaliados por **MAE**, **RMSE** e **$R^2$**.
- Gerar explicações locais com **LIME** e **SHAP** sobre as mesmas instâncias de teste nos modelos selecionados (com foco nos modelos de ensemble, como Random Forest e Gradient Boosting, tendo modelos mais simples/interpretáveis como referência).
- Avaliar a **fidelidade local** ($R^2$ local no LIME e erro de aditividade no SHAP), a **estabilidade** em **30 execuções controladas** (similaridade de Jaccard no top-5 e correlação de Spearman), a **remoção progressiva de atributos (*deletion curve*)** comparada a controle aleatório e a **complexidade / custo computacional** (atributos para 80% da atribuição absoluta e tempo de execução).
- Documentar os resultados, limitações, requisitos de auditoria/governança e conclusões em relatório científico (formato IEEE, 6 a 8 páginas) e apresentação/pôster.

## 4. Metodologia experimental

O projeto será desenvolvido em Python (Google Colab / VS Code) e versionado no GitHub, seguindo o fluxo abaixo:

1. **Obtenção e análise exploratória dos dados:** inspeção da base *Appliances Energy Prediction*, distribuições, valores ausentes, correlações (especialmente entre sensores térmicos/de umidade) e estrutura temporal.
2. **Pré-processamento e divisão cronológica:** remoção de `rv1` e `rv2`, criação de atributos temporais e divisão cronológica 70% / 15% / 15% ajustada sem vazamento de informação do futuro.
3. **Modelagem preditiva:** treinamento e avaliação de *Regressão Linear*, *Árvore de Decisão*, *Random Forest* e *Gradient Boosting* usando MAE, RMSE e $R^2$.
4. **Geração de explicações locais:** aplicação de LIME e SHAP nas mesmas instâncias de teste, com sementes controladas e configurações documentadas.
5. **Avaliação quantitativa das explicações:** cálculo de fidelidade local, estabilidade em 30 execuções (Jaccard top-5 e Spearman), *deletion curve* com controle aleatório, complexidade (80% da contribuição absoluta) e tempo computacional.
6. **Síntese, discussão e entregas:** geração de tabelas e gráficos, análise crítica das limitações (incluindo correlação entre variáveis e ausência de causalidade direta) e elaboração do relatório IEEE e do pôster.

## 5. Fundamentação científica

O trabalho *Fooling LIME and SHAP: Adversarial Attacks on Post hoc Explanation Methods*, de Slack e colaboradores (2020), fundamenta a discussão crítica sobre a confiabilidade e a vulnerabilidade de explicações pós-hoc.

O artigo é utilizado como base conceitual sobre os riscos de confiar acriticamente em explicações locais. **O projeto não reproduz o ataque adversarial dos autores**, focando na comparação experimental de LIME e SHAP na previsão de consumo de energia elétrica, em conjunto com as referências originais do LIME (Ribeiro et al., 2016), do SHAP (Lundberg e Lee, 2017) e da base de dados (Candanedo et al., 2017).

## 6. Estrutura do repositório

- `dados/` — documentação, fontes e instruções de acesso/preparação da base *Appliances Energy Prediction*.
- `notebooks/` — notebooks do Google Colab / Jupyter para análise exploratória, pré-processamento, modelagem e experimentos de XAI.
- `src/` — módulos Python reutilizáveis para pré-processamento, modelos, explicadores e métricas.
- `resultados/` — tabelas e figuras geradas pelos experimentos (organizadas por etapa/métrica).
- `relatorio/` — rascunhos e versão final do relatório científico (template IEEE, 6 a 8 páginas).
- `apresentacao/` — materiais da apresentação oral e template de pôster da disciplina.
- `requirements.txt` — dependências Python necessárias para reproduzir os experimentos.

## 7. Tecnologias previstas

- **Python 3.10+** (executado via **Google Colab** e/ou **VS Code**).
- **Scikit-learn** para modelagem preditiva e métricas de regressão (MAE, RMSE, $R^2$).
- **LIME** e **SHAP** para geração e análise de explicações locais.
- **NumPy**, **pandas**, **SciPy** e **Matplotlib** para manipulação de dados, testes estatísticos/métricas e visualização.
- **Git** e **GitHub** para controle de versão e integração da equipe.

## 8. Cronograma de marcos

- **Proposta revisada:** submetida e autorizada para prosseguimento dos experimentos.
- **Aula 17:** marco de linha de base (pré-processamento da base, modelos treinados e protótipo inicial de explicações).
- **Aula 30:** entrega do relatório final (IEEE, 6 a 8 páginas), código reproduzível e apresentação / pôster do projeto final.

## 9. Situação atual

A proposta revisada foi encaminhada para avaliação, o repositório está estruturado e a equipe está iniciando a execução experimental em ondas (base e quatro modelos preditivos primeiro, seguidos pelos experimentos de LIME e SHAP, consolidação de métricas, relatório IEEE e pôster).
```[cite: 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34]
