# Comparação Crítica de LIME e SHAP na Previsão do Consumo de Energia Elétrica

Repositório do projeto desenvolvido na disciplina **PGENE587 — Inteligência Artificial Explicável (XAI)**, do Programa de Pós-Graduação em Engenharia Elétrica (PPGEE) da Universidade Federal do Amazonas (UFAM).

## Equipe

- Moisés Levy
- Dallas Mota
- Rebecca Oliveira

## 1. Sobre o projeto

Este projeto propõe uma comparação experimental entre LIME (*Local Interpretable Model-agnostic Explanations*) e SHAP (*SHapley Additive exPlanations*) na explicação de previsões de consumo de energia elétrica produzidas por um modelo Random Forest.

A pesquisa busca investigar diferenças entre os métodos considerando a fidelidade, a estabilidade e a complexidade das explicações locais, com base em experimentos reproduzíveis e critérios de avaliação documentados.

### Pergunta de pesquisa

Em que medida LIME e SHAP diferem quanto à fidelidade, à estabilidade e à complexidade das explicações locais produzidas para modelos de previsão do consumo de energia elétrica?

## 2. Objetivos

- Selecionar uma base pública adequada à previsão numérica do consumo de energia elétrica.
- Treinar e avaliar um modelo Random Forest.
- Aplicar LIME e SHAP às mesmas instâncias de teste.
- Comparar as atribuições de importância e a concordância entre os métodos.
- Investigar a estabilidade e a complexidade das explicações sob condições experimentais controladas.
- Documentar os procedimentos, resultados, limitações e conclusões.

## 3. Metodologia experimental

O projeto será desenvolvido em Python, seguindo as etapas abaixo:

1. **Seleção e preparação dos dados:** identificação de uma base pública, análise de suas variáveis e definição dos procedimentos de preparação e divisão dos dados.
2. **Modelagem preditiva:** treinamento e avaliação de um modelo Random Forest para prever o consumo de energia elétrica.
3. **Geração das explicações:** aplicação de LIME e SHAP às mesmas instâncias de teste, com registro das configurações utilizadas.
4. **Avaliação das explicações:** definição e aplicação de procedimentos quantitativos para analisar fidelidade, estabilidade e complexidade.
5. **Comparação e discussão:** análise dos resultados por meio de tabelas, gráficos e discussão crítica das limitações observadas.

Os critérios operacionais das métricas e a base de dados serão definidos antes da análise experimental final. Caso a base escolhida apresente estrutura temporal, a estratégia de divisão dos dados considerará essa característica para reduzir o risco de vazamento de informações.

## 4. Fundamentação científica

O artigo *Fooling LIME and SHAP: Adversarial Attacks on Post hoc Explanation Methods*, de Slack e colaboradores (2020), constitui uma das referências que motivam a análise crítica da confiabilidade dos métodos de explicação.

O artigo será utilizado como fundamentação teórica. **O projeto não tem como objetivo reproduzir o ataque adversarial apresentado pelos autores**, mas realizar uma comparação experimental própria entre LIME e SHAP em uma aplicação de previsão do consumo de energia elétrica.

## 5. Estrutura do repositório

- `dados/` — instruções de obtenção, fontes e informações sobre a base selecionada.
- `notebooks/` — análises exploratórias e experimentos em Jupyter Notebook.
- `src/` — código Python do modelo, dos explicadores e das métricas.
- `resultados/` — tabelas, gráficos e resultados experimentais.
- `relatorio/` — documentos e versões do relatório científico.
- `apresentacao/` — materiais da apresentação do projeto.
- `requirements.txt` — dependências Python do projeto, a serem definidas conforme a implementação.

## 6. Tecnologias previstas

- Python 3.10 ou superior, sujeito à compatibilidade das bibliotecas selecionadas.
- Scikit-learn, para preparação dos dados e treinamento do Random Forest.
- LIME e SHAP, para geração das explicações.
- NumPy, pandas, SciPy e Matplotlib, conforme as necessidades dos experimentos.
- Git e GitHub, para controle de versão e colaboração.
- Jupyter Notebook ou VS Code, para desenvolvimento e análise.

## 7. Cronograma de marcos

- **Aula 17:** relatório de linha de base, conforme o cronograma da disciplina.
- **Aula 30:** relatório final, resultados experimentais e apresentação oral, conforme as orientações do docente.

## 8. Situação atual

O projeto encontra-se na fase de organização e definição experimental. A base de dados, as configurações definitivas e os procedimentos quantitativos de avaliação serão documentados à medida que forem estabelecidos pela equipe.
