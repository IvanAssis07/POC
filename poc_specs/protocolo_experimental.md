# Protocolo Experimental - POC 1
## Test-Driven Development in the AI Era

---

## 1. DESIGN EXPERIMENTAL

### 1.1 Variáveis Independentes
- **VI1**: Metodologia de Desenvolvimento
  - **Grupo A (AI-TDD)**: Ciclo Red-Green-Refactor assistido por IA
  - **Grupo B (Conventional+AI)**: Code-first seguido de geração de testes

### 1.2 Variáveis Dependentes (Métricas)

#### 1.2.1 Produtividade
- **P1**: Tempo Total de Implementação (em minutos)
  - **Medição**: Timestamp inicial → Timestamp final por feature
  - **Ferramenta**: Manual (logs timestamped) + script de análise
  
- **P2**: Número de Interações (Prompts)
  - **Medição**: Contagem de turnos de conversação com a IA por feature
  - **Granularidade**: Por feature + total
  
- **P3**: Razão LOC (Linhas de Código)
  - **Cálculo**: `LOC_Tests / LOC_Production`
  - **Ferramenta**: `cloc` ou `pygount`

#### 1.2.2 Cobertura
- **C1**: Line Coverage
  - **Meta**: ≥ 90%
  - **Ferramenta**: `pytest-cov`
  - **Comando**: `pytest --cov=src --cov-report=term-missing --cov-report=json`
  
- **C2**: Branch Coverage
  - **Meta**: ≥ 85%
  - **Ferramenta**: `pytest-cov` com `--cov-branch`
  - **Comando**: `pytest --cov=src --cov-branch --cov-report=json`

#### 1.2.3 Qualidade Interna
- **Q1**: Complexidade Ciclomática
  - **Ferramenta**: `radon cc`
  - **Comando**: `radon cc src/ -a -s`
  - **Métrica**: Average Complexity por módulo
  
- **Q2**: Acoplamento (Code Smells)
  - **Ferramenta**: `pylint` + `prospector`
  - **Comando**: `prospector src/ --output-format json`

#### 1.2.4 Robustez dos Testes
- **R1**: Mutation Score
  - **Ferramenta**: `mutmut`
  - **Comando**: `mutmut run --paths-to-mutate=src/`
  - **Métrica**: `killed_mutants / total_mutants`
  - **Meta**: ≥ 80%
  
- **R2**: Taxa Fail-to-Pass (apenas AI-TDD)
  - **Medição Manual**: Para cada ciclo TDD, verificar:
    1. Teste falha antes da implementação? (RED)
    2. Teste passa após implementação? (GREEN)
  - **Registro**: Planilha com status (PASS/FAIL) por test case
  - **Fórmula**: `(testes_RED_corretos / total_testes) * 100`
  - **Meta**: ≥ 90%

- **R3**: Taxa de Testes Corretos na Primeira Tentativa (NEW!)
  - **Medição**: Para cada teste gerado pela IA, verificar:
    1. Teste compila/executa sem erros de sintaxe?
    2. Teste falha pela razão CORRETA (ausência de funcionalidade)?
    3. IA não alucionou dependências/métodos inexistentes?
  - **Registro**: Campo `test_correct_first_try` (YES/NO) em `fail_to_pass_tracking.csv`
  - **Fórmula**: `(testes_corretos_primeira_tentativa / total_testes) * 100`
  - **Meta**: ≥ 70% (baseado em Yuan et al., 2024: 42.1% de testes gerados compilam)

#### 1.2.5 Qualidade Externa
- **E1**: Densidade de Defeitos
  - **Medição**: Bugs encontrados em testes de aceitação manual
  - **Cálculo**: `defeitos / KLOC`
  - **Protocolo**: Seguir checklist de aceitação da Kata

---

## 2. INSTRUMENTAÇÃO E FERRAMENTAS

### 2.1 Stack Tecnológico
```yaml
linguagem: Python 3.11+
framework_testes: pytest
cobertura: pytest-cov
mutacao: mutmut
qualidade: radon, pylint, prospector
versionamento: git (branches separadas)
modelo_ia: [DEFINIR: GPT-4, Claude, Gemini]
```

### 2.2 Estrutura de Branches
```
main
├── feature/ai-tdd          # Implementação com AI-TDD
│   ├── feature/accept-coins
│   ├── feature/select-product
│   └── ...
└── feature/conventional    # Implementação Conventional+AI
    ├── feature/accept-coins
    ├── feature/select-product
    └── ...
```

### 2.3 Convenções de Logging

#### 2.3.1 Arquivo de Log de Interações
Criar `logs/interactions_{branch}_{feature}.md`:

```markdown
# Feature: Accept Coins
## Branch: ai-tdd
## Data: 2025-11-23

### Interação 1 - [10:30:00]
**Prompt**:
```
Plan feature: Accept Coins following vending_machine_kata.md
```

**Resposta**: [copiar resposta completa]
**Duração**: 2min

### Interação 2 - [10:32:00]
...
```

#### 2.3.2 Planilha de Rastreamento Fail-to-Pass
`metrics/fail_to_pass_tracking.csv`:

```csv
feature,test_case,red_status,green_status,refactor_done,timestamp
accept-coins,test_accept_nickel,FAIL,PASS,YES,2025-11-23T10:45:00
accept-coins,test_reject_penny,FAIL,PASS,YES,2025-11-23T10:50:00
```

---

## 3. PROCEDIMENTO EXPERIMENTAL

### 3.1 Preparação (PRÉ-EXPERIMENTO)

1. **Setup do ambiente**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install pytest pytest-cov mutmut radon pylint prospector
   ```

2. **Criação da estrutura de diretórios**:
   ```
   POC_1/
   ├── src/
   ├── tests/
   ├── logs/
   ├── metrics/
   └── specs/
   ```

3. **Definir prompts base** (em `.ai-rules/`):
   - Prompt para Planner (AI-TDD)
   - Prompt para Executor (AI-TDD)
   - Prompt para Code Generator (Conventional)
   - Prompt para Test Generator (Conventional)

### 3.2 Execução - GRUPO A (AI-TDD)

**Para cada Feature da Vending Machine Kata:**

1. **Checkout da branch**:
   ```bash
   git checkout -b feature/ai-tdd/accept-coins
   ```

2. **Iniciar log de tempo**:
   ```bash
   echo "START: $(date -Iseconds)" >> logs/time_ai-tdd.log
   ```

3. **Planejamento**:
   - Comando: `Plan feature: {feature_name}`
   - Salvar: `specs/{feature_name}/requirements.md`
   - Registrar interação em `logs/interactions_ai-tdd_{feature}.md`

4. **Ciclo TDD (Iterativo)**:
   
   **a) RED Phase**:
   - Solicitar à IA: "Generate test for requirement X.Y (should FAIL)"
   - Executar: `pytest tests/test_{feature}.py -v`
   - **Verificar falha** → Registrar em `fail_to_pass_tracking.csv`
   
   **b) GREEN Phase**:
   - Solicitar à IA: "Implement minimum code to pass test X"
   - Executar: `pytest tests/test_{feature}.py -v`
   - **Verificar sucesso** → Registrar em `fail_to_pass_tracking.csv`
   
   **c) REFACTOR Phase**:
   - Solicitar à IA: "Refactor implementation maintaining tests green"
   - Executar: `pytest tests/test_{feature}.py -v`
   - Registrar se refatoração foi feita

5. **Coleta de Métricas (Pós-Feature)**:
   ```bash
   # Cobertura
   pytest --cov=src --cov-branch --cov-report=json --cov-report=term-missing
   mv coverage.json metrics/coverage_ai-tdd_{feature}.json
   
   # Complexidade
   radon cc src/ -a -s -j > metrics/complexity_ai-tdd_{feature}.json
   
   # Mutation Testing
   mutmut run --paths-to-mutate=src/
   mutmut junitxml > metrics/mutmut_ai-tdd_{feature}.xml
   ```

6. **Finalizar log de tempo**:
   ```bash
   echo "END: $(date -Iseconds)" >> logs/time_ai-tdd.log
   ```

7. **Commit**:
   ```bash
   git add .
   git commit -m "feat(ai-tdd): implement {feature_name}"
   ```

### 3.3 Execução - GRUPO B (Conventional+AI)

**Para cada Feature da Vending Machine Kata:**

1. **Checkout da branch**:
   ```bash
   git checkout -b feature/conventional/accept-coins
   ```

2. **Iniciar log de tempo**:
   ```bash
   echo "START: $(date -Iseconds)" >> logs/time_conventional.log
   ```

3. **Geração do Código (Code-First)**:
   - Comando: `Implement feature: {feature_name} based on vending_machine_kata.md`
   - **NÃO** solicitar testes nesta fase
   - Registrar interação

4. **Geração dos Testes (Test-After)**:
   - Comando: `Generate comprehensive tests for {feature_name}`
   - Executar: `pytest tests/test_{feature}.py -v`
   - Corrigir até testes passarem

5. **Coleta de Métricas** (mesma estrutura do AI-TDD)

6. **Finalizar e commit**

### 3.4 Testes de Aceitação (Qualidade Externa)

**Após completar TODAS as features em AMBAS as branches:**

1. **Criar checklist de aceitação manual**:
   ```markdown
   # Checklist de Aceitação - Vending Machine
   
   ## Cenário 1: Compra bem-sucedida
   - [ ] Inserir 2 quarters → Display mostra $0.50
   - [ ] SELECT CHIPS → Display mostra THANK YOU
   - [ ] Verificar display novamente → Mostra INSERT COIN
   
   ## Cenário 2: Dinheiro insuficiente
   ...
   ```

2. **Executar manualmente** em ambas implementações

3. **Registrar defeitos** em `metrics/defects_{branch}.csv`:
   ```csv
   scenario,expected,actual,severity,branch
   buy_chips,THANK YOU,PRICE $0.50,HIGH,conventional
   ```

---

## 4. ANÁLISE DE DADOS

### 4.1 Processamento de Métricas

Criar script `scripts/analyze_metrics.py`:

```python
import json
import pandas as pd
from pathlib import Path

def calculate_metrics(branch: str):
    """Consolida métricas de uma branch"""
    
    # Cobertura
    coverage_files = Path(f"metrics/").glob(f"coverage_{branch}_*.json")
    coverage_data = [json.load(f.open()) for f in coverage_files]
    
    # Complexidade
    complexity_files = Path(f"metrics/").glob(f"complexity_{branch}_*.json")
    
    # Mutation Score
    # ... (processar XMLs do mutmut)
    
    return {
        "branch": branch,
        "avg_line_coverage": ...,
        "avg_branch_coverage": ...,
        "avg_complexity": ...,
        "mutation_score": ...,
        "total_prompts": ...,
        "total_time_minutes": ...
    }

# Gerar relatório comparativo
ai_tdd_metrics = calculate_metrics("ai-tdd")
conventional_metrics = calculate_metrics("conventional")

comparison_df = pd.DataFrame([ai_tdd_metrics, conventional_metrics])
comparison_df.to_csv("metrics/final_comparison.csv", index=False)
```

### 4.2 Testes Estatísticos

Para cada métrica, aplicar:

- **Teste t de Student** (se n > 30) ou **Mann-Whitney U** (se n ≤ 30)
- **Nível de significância**: α = 0.05
- **Reportar**: média, desvio padrão, p-value, effect size (Cohen's d)

### 4.3 Visualizações

Gerar gráficos comparativos:
- Boxplot de complexidade ciclomática
- Barras de cobertura (line vs branch)
- Scatter de tempo vs mutation score
- Heatmap de fail-to-pass rate

---

## 5. AMEAÇAS À VALIDADE

### 5.1 Validade Interna
- **Viés do pesquisador**: Você desenvolverá ambas abordagens
  - **Mitigação**: Seguir protocolo estrito, gravar todas interações
  
- **Ordem de implementação**: Fazer AI-TDD primeiro pode influenciar
  - **Mitigação**: Alternar ordem entre features ou usar diferentes features

### 5.2 Validade Externa
- **Generalização limitada**: Um único sistema
  - **Reconhecer**: Limitação explícita no relatório
  - **POC II**: Expandir para 2+ sistemas

### 5.3 Validade de Construção
- **Métricas capturam qualidade?**
  - **Mitigação**: Usar múltiplas métricas (triangulação)
  - **Citar literatura**: Justificar escolha de cada métrica

---

## 6. CRONOGRAMA REVISADO (10 SEMANAS)

| Semana | Atividade |
|--------|-----------|
| 1-2    | ✅ Revisão bibliográfica (FEITO) |
| 3      | Setup experimental + Definir prompts base |
| 4      | Implementar GRUPO A (AI-TDD) - Features 1-3 |
| 5      | Implementar GRUPO A (AI-TDD) - Features 4-6 + Métricas |
| 6      | Implementar GRUPO B (Conventional) - Features 1-3 |
| 7      | Implementar GRUPO B (Conventional) - Features 4-6 + Métricas |
| 8      | Testes de aceitação + Análise estatística |
| 9      | Escrita do relatório |
| 10     | Revisão + Entrega |

---

## 7. ENTREGÁVEIS

- [ ] Código fonte (2 branches completas)
- [ ] Logs de interação (todos prompts e respostas)
- [ ] Planilhas de métricas (CSV/JSON)
- [ ] Scripts de análise
- [ ] Relatório final com:
  - Tabela comparativa de métricas
  - Análise estatística
  - Discussão de ameaças à validade
  - Conclusões e próximos passos (POC II)

---

## REFERÊNCIAS DO PROTOCOLO

[1] Wohlin et al., "Experimentation in Software Engineering", Springer, 2012.
[2] Juristo & Moreno, "Basics of Software Engineering Experimentation", Springer, 2001.
[3] Ahmed et al., "TDD-Bench Verified", 2024 (para métrica Fail-to-Pass).
