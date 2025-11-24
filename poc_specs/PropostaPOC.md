## UNIVERSIDADE FEDERAL DE MINAS GERAIS

### Departamento de Ciência da Computação

# Test Driven Development in the AI

# Era

## Aluno: Ivan Vilaça de Assis

## Orientador: Marco Túlio Valente

## Tipo de Pesquisa: Mista

### Belo Horizonte

### agosto/


## 1 Introdução

O paradigma de desenvolvimento de software atravessa uma transformação impulsio-
nada pela ascensão dos Modelos de Linguagem de Larga Escala (LLMs). Ferramentas
de geração de código baseadas nesses modelos prometem um aumento substancial na
produtividade, mas essa aceleração introduz um desafio crítico relacionado à qualidade,
manutenibilidade e, principalmente, à testabilidade do código gerado. Neste contexto,
o Desenvolvimento Guiado por Testes (TDD) - uma metodologia consolidada que preza
pela construção de software robusto através de um ciclo iterativo de testes e refatoração -
surge como um contraponto disciplinar. A questão central a ser investigada neste projeto
é: se é possível e como os princípios do TDD podem ser adaptados para guiar o desen-
volvimento assistido por IA, de modo a garantir a qualidade do software sem anular os
ganhos de produtividade?

### 1.1 Objetivos

**1.1.1 Objetivo Geral (a ser atingido ao final do POC II)**

Propor, implementar e validar empiricamente uma metodologia TDD adaptada para o
desenvolvimento de software assistido por Inteligência Artificial, através de estudos de
caso comparativos.

**1.1.2 Objetivos Específicos (POC I)**

- Realizar uma revisão bibliográfica detalhada sobre o TDD, explicando essa técnica
    e seus princípios.
- Formular uma metodologia adaptada sobre o uso de TDD no cenário atual, deno-
    minada "AI-TDD".
- Desenvolver um primeiro sistema de prova de conceito (Estudo de Caso 1) utili-
    zando duas abordagens: a metodologia AI-TDD e um fluxo de desenvolvimento
    convencional assistido por IA, no qual primeiro fazemos o código e depois os seus
    testes.
- Realizar uma análise preliminar comparativa da robustez e qualidade do sistema
    gerado por ambas as abordagens.

**1.1.3 Objetivos Específicos (a prever para POC II)**

- Expandir a validação empírica através do desenvolvimento de sistemas adicionais
    (Estudos de Caso 2 e 3).
- Realizar uma análise comparativa aprofundada, consolidando os dados de todos os
    estudos de caso.
- Documentar as conclusões sobre a eficácia da metodologia AI-TDD.


## 2 Referencial Teórico

No trabalho, será detalhado o ciclo "Red-Green-Refactor", com base em artigos científicos,
na literatura clássica de autores como Kent Beck, e serão discutidos tanto os benefícios
consolidados da prática — como a melhoria do design do código e a criação de uma suíte
de testes de regressão — quanto os desafios em sua aplicação.
Em seguida, o foco será direcionado à intersecção desta metodologia com as tecnologias
de IA. Será conduzida uma revisão da literatura para buscar um resumo das soluções e
discussões já existentes sobre o uso de TDD em conjunto com Modelos de Linguagem
de Larga Escala (LLMs). Esta análise crítica do estado da arte permitirá comparar as
abordagens atuais com a metodologia que será proposta neste projeto, a fim de identificar
a lacuna de conhecimento que o trabalho busca preencher e destacar sua relevância.

## 3 Metodologia

A metodologia será dividida em fases sequenciais, distribuídas entre POC I e POC II,
para garantir um desenvolvimento estruturado e progressivo.

### 3.1 Fase 1 (POC I) - Fundamentação e Definição

- **Passo 1.1:** Revisão Bibliográfica Sistemática.
- **Passo 1.2:** Definição da Metodologia "AI-TDD", com uma possível sugestão de um
    guia de prompts e um fluxo de trabalho detalhado que orienta o desenvolvedor a
    solicitar os testes à IA antes do código de produção.

### 3.2 Fase 2 (POC I) - Execução do Estudo de Caso 1

- **Passo 2.1:** Especificação detalhada do Sistema 1, um sistema autocontido e com
    complexidade de negócio superior a um CRUD simples.
- **Passo 2.2: Definição do Ferramental de IA:** Para garantir que a comparação
    seja focada exclusivamente na metodologia, **um único modelo de IA generativa**
    **será escolhido** (ex: GPT-4, Gemini 2.5) e utilizado em ambas as abordagens
    do experimento. O objetivo não é avaliar modelos de IA, mas sim o processo de
    desenvolvimento. A linguagem (Python ou Java/Kotlin) também será fixada.
- **Passo 2.3:** Desenvolvimento do Sistema 1 com a abordagem (A) "AI-TDD".
- **Passo 2.4:** Desenvolvimento do Sistema 1 com a abordagem (B) "Convencional +
    IA"(geração de código seguida pela criação de testes).
- **Passo 2.5: Coleta de Métricas:** Serão coletadas métricas quantitativas e quali-
    tativas para uma comparação objetiva:
       **- Qualidade Interna:** Cobertura de Teste (%), Pontuação de Teste de Mutação
          e Complexidade Ciclomática.
       **- Qualidade Externa:** Densidade de Defeitos (bugs encontrados em testes de
          aceitação).


**- Produtividade:** Tempo de Desenvolvimento por Funcionalidade e Número
    de Interações com a IA.

### 3.3 Fase 3 (a ser executada em POC II) - Expansão e Análise

- **Passo 3.1:** Execução dos Estudos de Caso 2 e 3, replicando os passos da Fase 2.
- **Passo 3.2:** Análise Comparativa Consolidada dos dados de todos os estudos, pos-
    sivelmente com tratamento estatístico.
- **Passo 3.3:** Formulação das Conclusões Finais.

## 4 Resultados Esperados

### 4.1 Ao Final do POC I

Ao final do POC I, espera-se consolidar a fundamentação teórica será materializada em um
relatório detalhado da revisão bibliográfica sobre TDD no desenvolvimento de software,
acompanhado pela documentação formal que descreve a metodologia "AI-TDD"proposta.
No âmbito prático, será entregue o código-fonte completo do Sistema 1, desenvolvido sob
as duas abordagens comparativas. Este artefato servirá como base para a elaboração
de um relatório de análise preliminar, que apresentará e discutirá as métricas coletadas
durante a execução do Estudo de Caso 1.

### 4.2 Ao Final do POC II (Resultado Geral)

Com a conclusão do trabalho no POC II, o escopo prático será expandido através da
entrega do código-fonte dos Sistemas 2 e 3. Estes novos artefatos, somados ao primeiro
estudo de caso, fornecerão a base empírica necessária para a elaboração de um relatório
comparativo. Este documento apresentará a análise consolidada de todos os estudos de
caso, com o objetivo de validar a eficácia do TDD no cenário atual.

## 5 Etapas e Cronograma (POC I)

A seguir temos um cronograma tentativo, levando em conta a finalização da POC 1 até o
dia 27 de novembro, o que a partir da data de hoje totaliza-se 10 semanas.

- **Semanas 1-4:** Revisão Bibliográfica e aprofundamento teórico.
- **Semana 3-4:** Especificação do Sistema 1 e definição detalhada das métricas de
    coleta.
- **Semanas 4-5:** Definição e documentação da metodologia "AI-TDD"e dos prompts.
- **Semanas 6-8:** Desenvolvimento prático do Estudo de Caso 1 (ambas as aborda-
    gens).
- **Semanas 9-10:** Análise dos dados coletados e escrita do relatório final de POC I.


## 6 Referências Bibliográficas

## Referências

[1] K. Beck, _Test-Driven Development: By Example_. Addison-Wesley Professional, 2003.

[2] N. S. Mathews and M. Nagappan, "Test-Driven Development for Code Generation"

[3] T. Ahmed, M. Hirzel, R. Pan, A. Shinnar, and S. Sinha, "TDD-Bench Verified: Can
LLMs Generate Tests for Issues Before They Get Resolved?"

[4] S. Piya and A. Sullivan, "LLM4TDD: Best Practices for Test Driven Development
Using Large Language Models"


