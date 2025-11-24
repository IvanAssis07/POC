# Vending Machine Kata - POC1 TCC

## 📋 Sobre este Projeto

Este repositório contém o código de uma **Prova de Conceito (POC)** para um Trabalho de Conclusão de Curso que investiga **Test-Driven Development (TDD) na Era da Inteligência Artificial**.

### 🎯 Objetivo

Comparar empiricamente duas metodologias de desenvolvimento assistido por IA:

1. **AI-TDD**: Ciclo Red-Green-Refactor com assistência de IA (teste primeiro)
2. **Conventional+AI**: Desenvolvimento code-first seguido de geração de testes

### 📦 Sistema Implementado

**Vending Machine Kata** - Um sistema de máquina de vendas com:
- Aceitação de moedas
- Seleção de produtos
- Cálculo de troco
- Gerenciamento de estoque
- Interface CLI

## 🏗️ Estrutura do Projeto

```
POC_1/
├── .ai-rules/              # Regras para assistência de IA
│   ├── product.md          # Visão do produto
│   ├── tech.md             # Stack tecnológico
│   └── structure.md        # Convenções de código
├── .github/
│   ├── copilot-instructions.md
│   └── copilot-personas/   # Personas do GitHub Copilot
├── poc_specs/              # Documentação da POC
│   ├── PropostaPOC.md
│   ├── revisao_bibliografica.md
│   ├── vending_machine_kata.md
│   └── protocolo_experimental.md
├── specs/                  # Especificações por feature
├── src/                    # Código de produção
│   ├── domain/             # Lógica de negócio
│   └── interface/          # CLI
├── tests/                  # Testes automatizados
├── logs/                   # Logs de interação com IA
├── metrics/                # Métricas coletadas
└── scripts/                # Scripts de análise
```

## 🚀 Quick Start

### Pré-requisitos

- Python 3.11+
- pip

### Instalação

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente (Linux/Mac)
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### Executar Testes

```bash
# Executar todos os testes com cobertura
pytest

# Ver cobertura em HTML
pytest --cov=src --cov-report=html
open htmlcov/index.html
```

### Executar Mutation Testing

```bash
# Executar mutation testing
mutmut run --paths-to-mutate=src/

# Ver resultados
mutmut results
```

## 📊 Métricas Coletadas

Este experimento coleta as seguintes métricas:

### Produtividade
- ⏱️ **Tempo Total de Implementação** (minutos)
- 💬 **Número de Interações** com IA (prompts)
- 📝 **Razão LOC**: `LOC_Tests / LOC_Production`

### Cobertura
- 📈 **Line Coverage** (meta: ≥ 90%)
- 🌿 **Branch Coverage** (meta: ≥ 85%)

### Qualidade Interna
- 🔢 **Complexidade Ciclomática** (meta: < 10 por função)
- 🔗 **Acoplamento** (code smells)

### Robustez dos Testes
- 🧬 **Mutation Score** (meta: ≥ 80%)
- ✅ **Taxa Fail-to-Pass** (apenas AI-TDD)

### Qualidade Externa
- 🐛 **Densidade de Defeitos** (bugs em testes de aceitação)

## 🔬 Metodologia

### Branches Experimentais

```
main
├── feature/ai-tdd              # Implementação AI-TDD
│   ├── feature/ai-tdd/accept-coins
│   ├── feature/ai-tdd/select-product
│   └── ...
└── feature/conventional        # Implementação Conventional
    ├── feature/conventional/accept-coins
    ├── feature/conventional/select-product
    └── ...
```

### Workflow AI-TDD

1. **Plan**: `Plan feature: <feature_name>`
2. **Red**: Gerar teste que falha
3. **Green**: Implementar código mínimo para passar
4. **Refactor**: Melhorar código mantendo testes verdes
5. **Coletar Métricas**: Executar scripts de análise

### Workflow Conventional

1. **Code**: Gerar código da feature
2. **Test**: Gerar testes para o código
3. **Fix**: Corrigir até testes passarem
4. **Coletar Métricas**: Executar scripts de análise

## 📈 Analisando Resultados

### Coletar Métricas de uma Feature

```bash
# Cobertura
./scripts/collect_coverage.sh ai-tdd accept-coins

# Mutation Testing
./scripts/run_mutation_tests.sh ai-tdd accept-coins

# Complexidade
radon cc src/ -a -s -j > metrics/complexity_ai-tdd_accept-coins.json
```

### Comparar Ambas Abordagens

```bash
python scripts/analyze_metrics.py --compare
```

Saída esperada:
```
📊 COMPARAÇÃO DE MÉTRICAS
================================================================================
branch          avg_line_coverage  avg_complexity  total_time_minutes  ...
ai-tdd          92.5               4.2             120
conventional    88.3               6.8             95
================================================================================

📊 DIFERENÇAS PERCENTUAIS (AI-TDD vs Conventional)
================================================================================
📈 avg_line_coverage: +4.76%
📉 avg_complexity: -38.24%
📈 total_time_minutes: +26.32%
...
```

## 🧪 Stack Tecnológico

- **Linguagem**: Python 3.11+
- **Framework de Testes**: pytest + pytest-cov
- **Mutation Testing**: mutmut
- **Análise de Código**: radon, pylint, prospector
- **Formatação**: black, isort
- **Type Checking**: mypy

## 📚 Documentação Adicional

- [Proposta da POC](poc_specs/PropostaPOC.md)
- [Revisão Bibliográfica](poc_specs/revisao_bibliografica.md)
- [Especificação da Kata](poc_specs/vending_machine_kata.md)
- [Protocolo Experimental](poc_specs/protocolo_experimental.md)

## 🤝 Sistema de Personas (GitHub Copilot)

Este projeto usa personas especializadas para desenvolvimento:

- **Planner** (`Plan feature: ...`): Cria especificações técnicas
- **Executor** (`Implement task: ...`): Implementa código
- **Reviewer** (`review code`): Valida qualidade

Veja [.github/copilot-instructions.md](.github/copilot-instructions.md) para detalhes.

## 📝 Convenções de Código

- **Type Hints**: Obrigatório em todo código de produção
- **Docstrings**: Google Style
- **Testes**: Padrão DADO-QUANDO-ENTÃO
- **Complexidade**: Máximo 10 por função
- **Cobertura**: Mínimo 90% (line), 85% (branch)

## 🎓 Contexto Acadêmico

**Aluno**: Ivan Vilaça de Assis  
**Orientador**: Marco Túlio Valente  
**Instituição**: UFMG - Departamento de Ciência da Computação  
**Ano**: 2025  

## 📄 Licença

Este projeto é parte de um trabalho acadêmico (TCC).

## 🔗 Links Úteis

- [Vending Machine Kata Original](https://github.com/guyroyse/vending-machine-kata)
- [Test-Driven Development: By Example (Kent Beck)](https://www.amazon.com/Test-Driven-Development-Kent-Beck/dp/0321146530)

---

**Status**: 🚧 Em desenvolvimento (POC I)
