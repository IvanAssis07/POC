# 🚀 Guia Prático de Execução - POC1

Este documento fornece um passo-a-passo completo para executar o experimento da POC1.

---

## 📋 CHECKLIST PRÉ-EXPERIMENTO

### ✅ 1. Setup do Ambiente

```bash
# 1. Criar e ativar ambiente virtual
cd ~/Documents/UFMG/2025_2/POC1/POC_1
python3.11 -m venv venv
source venv/bin/activate

# 2. Instalar dependências
pip install --upgrade pip
pip install -r requirements.txt

# 3. Verificar instalação
pytest --version
mutmut --version
radon --version

# 4. Criar estrutura de diretórios
mkdir -p src/domain src/interface tests/domain tests/interface specs
```

### ✅ 2. Definir Modelo de IA

**DECISÃO CRÍTICA**: Escolha UM modelo e documente:

```bash
# Criar arquivo de registro
echo "MODELO ESCOLHIDO: [GPT-4 / Claude 3.5 / Gemini 2.0]" > logs/ai_model.txt
echo "DATA: $(date)" >> logs/ai_model.txt
echo "JUSTIFICATIVA: [sua justificativa]" >> logs/ai_model.txt
```

### ✅ 3. Preparar Templates

```bash
# Copiar template de log de interações
cat > logs/TEMPLATE_interactions.md << 'EOF'
# Feature: [NOME DA FEATURE]
## Branch: [ai-tdd/conventional]
## Data: [DATA]

### Interação 1 - [HH:MM:SS]
**Prompt**:
```
[copiar prompt exato]
```

**Resposta**: 
[copiar resposta completa da IA]

**Duração**: [X]min

---
EOF
```

---

## 🔵 EXECUÇÃO - GRUPO A (AI-TDD)

### Feature 1: Accept Coins

#### Passo 1: Criar Branch
```bash
git checkout -b feature/ai-tdd/accept-coins
```

#### Passo 2: Iniciar Log de Tempo
```bash
echo "START: $(date -Iseconds)" >> logs/time_ai-tdd.log
```

#### Passo 3: Criar Log de Interações
```bash
cp logs/TEMPLATE_interactions.md logs/interactions_ai-tdd_accept-coins.md
# Editar header com data/feature
```

#### Passo 4: Planejamento (Usar Persona Planner)

**Prompt**:
```
Plan feature: Accept Coins

Baseado em @vending_machine_kata.md, crie a especificação completa seguindo @planner.md

Feature: Accept Coins
- Aceitar nickels (5¢), dimes (10¢), quarters (25¢)
- Rejeitar pennies (1¢)
- Atualizar display com saldo atual
- Moedas rejeitadas vão para coin return
```

**Ações**:
1. Copiar prompt exato para `logs/interactions_ai-tdd_accept-coins.md`
2. Executar comando no Copilot Chat
3. Copiar resposta completa para o log
4. Aprovar ou refinar `requirements.md`, `design.md`, `tasks.md`
5. Salvar arquivos em `specs/accept-coins/`

#### Passo 5: Ciclo TDD (Iterativo)

**Para cada requisito em `specs/accept-coins/tasks.md`:**

##### 🔴 RED PHASE

**Prompt**:
```
Implement task: [número da task]

Generate a FAILING test for:
[copiar texto da task]

Requirement: [copiar critério de aceitação EARS]

Follow:
- @tech.md for pytest conventions
- @structure.md for test naming
- Test MUST fail when run

File: tests/domain/test_vending_machine.py
```

**Ações**:
1. Registrar interação no log
2. Copiar código de teste gerado
3. Criar arquivo `tests/domain/test_vending_machine.py` (se não existir)
4. Executar teste:
   ```bash
   pytest tests/domain/test_vending_machine.py::TestAcceptCoins::test_[nome] -v
   ```
5. **VERIFICAR QUE FALHOU** ❌
6. Registrar em `metrics/fail_to_pass_tracking.csv`:
   ```csv
   accept-coins,test_accept_nickel,FAIL,,NO,2025-11-23T14:30:00,ai-tdd
   ```

##### 🟢 GREEN PHASE

**Prompt**:
```
Implement task: [número da task] - Minimal Implementation

Write the MINIMUM code to make this test pass:

[copiar teste gerado]

Follow:
- @structure.md for architecture
- Domain layer only (src/domain/)
- No premature optimization
- Type hints required
```

**Ações**:
1. Registrar interação
2. Copiar código gerado
3. Criar arquivo `src/domain/vending_machine.py` (ou editar)
4. Executar teste:
   ```bash
   pytest tests/domain/test_vending_machine.py::TestAcceptCoins::test_[nome] -v
   ```
5. **VERIFICAR QUE PASSOU** ✅
6. Atualizar `metrics/fail_to_pass_tracking.csv`:
   ```csv
   accept-coins,test_accept_nickel,FAIL,PASS,NO,2025-11-23T14:30:00,ai-tdd
   ```

##### ♻️ REFACTOR PHASE

**Prompt** (apenas se houver duplicação/code smell):
```
Implement task: [número da task] - Refactoring

Refactor this code while keeping all tests green:

[copiar código atual]

Improve:
- Remove duplication
- Better naming
- Simplify logic

Constraint: ALL tests must remain GREEN
```

**Ações**:
1. Registrar interação (se houver)
2. Aplicar refatoração
3. Executar TODOS os testes:
   ```bash
   pytest tests/domain/ -v
   ```
4. **VERIFICAR QUE TODOS PASSAM** ✅✅✅
5. Atualizar CSV:
   ```csv
   accept-coins,test_accept_nickel,FAIL,PASS,YES,2025-11-23T14:30:00,ai-tdd
   ```

**Repetir RED-GREEN-REFACTOR** para cada task até completar a feature.

#### Passo 6: Coletar Métricas da Feature

```bash
# Cobertura
./scripts/collect_coverage.sh ai-tdd accept-coins

# Complexidade
radon cc src/domain/ -a -s -j > metrics/complexity_ai-tdd_accept-coins.json

# Ver complexidade
radon cc src/domain/ -a -s
```

#### Passo 7: Finalizar Log de Tempo
```bash
echo "END: $(date -Iseconds)" >> logs/time_ai-tdd.log
```

#### Passo 8: Commit
```bash
git add .
git commit -m "feat(ai-tdd): implement accept-coins feature

- Added coin validation logic
- Implemented balance tracking
- Display shows current amount
- Pennies rejected to coin return

Coverage: [X]%
Complexity: [Y] avg
Tests: [Z] passing"
```

#### Passo 9: Repetir para Próximas Features

- `feature/ai-tdd/select-product`
- `feature/ai-tdd/make-change`
- `feature/ai-tdd/return-coins`
- `feature/ai-tdd/sold-out`
- `feature/ai-tdd/exact-change`
- `feature/ai-tdd/restock`
- `feature/ai-tdd/collect-revenue`
- `feature/ai-tdd/update-price`

#### Passo 10: Mutation Testing (Após TODAS as features)

```bash
# Executar mutation testing
./scripts/run_mutation_tests.sh ai-tdd complete

# Analisar resultados
mutmut show 1  # Ver mutante 1
mutmut show 2  # Ver mutante 2
# ...

# Calcular mutation score manualmente
# Mutation Score = (killed / total) * 100
```

---

## 🔴 EXECUÇÃO - GRUPO B (Conventional+AI)

### Feature 1: Accept Coins

#### Passo 1: Criar Branch
```bash
git checkout main
git checkout -b feature/conventional/accept-coins
```

#### Passo 2: Iniciar Log de Tempo
```bash
echo "START: $(date -Iseconds)" >> logs/time_conventional.log
```

#### Passo 3: Criar Log de Interações
```bash
cp logs/TEMPLATE_interactions.md logs/interactions_conventional_accept-coins.md
```

#### Passo 4: Geração do Código (CODE-FIRST)

**Prompt**:
```
Implement feature: Accept Coins

Based on @vending_machine_kata.md, implement the complete feature:

Accept Coins:
- Accept valid coins (nickel 5¢, dime 10¢, quarter 25¢)
- Reject invalid coins (penny 1¢) to coin return
- Track current balance
- Display shows current amount or "INSERT COIN"

Follow:
- @structure.md for architecture (domain layer)
- @tech.md for Python conventions
- Type hints required
- NO TESTS YET (code-first approach)

File: src/domain/vending_machine.py
```

**Ações**:
1. Registrar interação completa
2. Copiar código gerado
3. Criar arquivo `src/domain/vending_machine.py`
4. **NÃO executar testes** (não existem ainda)

#### Passo 5: Geração dos Testes (TEST-AFTER)

**Prompt**:
```
Generate comprehensive tests for Accept Coins feature

Code to test:
[copiar código gerado no passo anterior]

Create complete test suite covering:
- All acceptance criteria from @vending_machine_kata.md
- Edge cases
- Error conditions

Follow:
- @tech.md for pytest conventions
- @structure.md for test structure
- Achieve ≥90% coverage

File: tests/domain/test_vending_machine.py
```

**Ações**:
1. Registrar interação
2. Copiar testes gerados
3. Criar arquivo `tests/domain/test_vending_machine.py`
4. Executar testes:
   ```bash
   pytest tests/domain/test_vending_machine.py -v
   ```

#### Passo 6: Correções (se necessário)

Se testes falharem:

**Prompt**:
```
Fix failing tests

Failing test output:
[copiar output do pytest]

Fix the implementation to make all tests pass.
```

**Repetir** até todos os testes passarem ✅

#### Passo 7: Coletar Métricas

```bash
# Mesmo processo do AI-TDD
./scripts/collect_coverage.sh conventional accept-coins
radon cc src/domain/ -a -s -j > metrics/complexity_conventional_accept-coins.json
```

#### Passo 8: Finalizar e Commit

```bash
echo "END: $(date -Iseconds)" >> logs/time_conventional.log

git add .
git commit -m "feat(conventional): implement accept-coins feature

Coverage: [X]%
Complexity: [Y] avg
Tests: [Z] passing"
```

#### Passo 9: Repetir para Próximas Features

(Mesmas features do AI-TDD)

---

## 🧪 TESTES DE ACEITAÇÃO (Ambas Branches)

### Passo 1: Implementar CLI

Após completar TODAS as features em ambas branches, implementar CLI:

**Branch**: `feature/ai-tdd/cli` e `feature/conventional/cli`

```python
# src/interface/cli.py
# Implementar interface descrita em vending_machine_kata.md
```

### Passo 2: Criar Checklist de Aceitação

```bash
cat > poc_specs/acceptance_checklist.md << 'EOF'
# Checklist de Aceitação Manual

## Cenário 1: Compra bem-sucedida com troco exato
- [ ] Inserir QUARTER → Display: $0.25
- [ ] Inserir QUARTER → Display: $0.50
- [ ] SELECT CHIPS → Display: THANK YOU
- [ ] Verificar display → Display: INSERT COIN
- [ ] Verificar coin return → Vazio

## Cenário 2: Compra com troco
- [ ] Inserir QUARTER → Display: $0.25
- [ ] Inserir QUARTER → Display: $0.50
- [ ] Inserir DIME → Display: $0.60
- [ ] SELECT CHIPS → Display: THANK YOU
- [ ] Verificar coin return → 1 DIME (troco de $0.10)

## Cenário 3: Dinheiro insuficiente
...
EOF
```

### Passo 3: Executar Testes Manualmente

```bash
# Branch AI-TDD
git checkout feature/ai-tdd/cli
python src/interface/cli.py

# Executar cada cenário do checklist
# Registrar defeitos em metrics/defects.csv:
# scenario,expected,actual,severity,branch,timestamp
# cenario_1,THANK YOU,PRICE $0.50,HIGH,ai-tdd,2025-11-23T15:00:00

# Branch Conventional
git checkout feature/conventional/cli
python src/interface/cli.py

# Repetir mesmos cenários
```

---

## 📊 ANÁLISE FINAL

### Passo 1: Executar Script de Análise

```bash
python scripts/analyze_metrics.py --compare
```

### Passo 2: Gerar Visualizações

```python
# scripts/plot_results.py (criar se necessário)
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("metrics/final_comparison.csv")

# Gráfico de cobertura
fig, ax = plt.subplots()
df.plot(x='branch', y=['avg_line_coverage', 'avg_branch_coverage'], 
        kind='bar', ax=ax)
plt.savefig("metrics/coverage_comparison.png")

# Gráfico de complexidade
# ...
```

### Passo 3: Análise Estatística

```python
# scripts/statistical_analysis.py
from scipy import stats
import pandas as pd

# Carregar dados
ai_tdd_complexity = [...]  # Extrair de JSONs
conventional_complexity = [...]

# Teste t
t_stat, p_value = stats.ttest_ind(ai_tdd_complexity, conventional_complexity)

print(f"t-statistic: {t_stat}")
print(f"p-value: {p_value}")
print(f"Significant? {p_value < 0.05}")
```

---

## 📝 DICAS PRÁTICAS

### ✅ Boas Práticas

1. **Documente TUDO**: Cada prompt, cada resposta, cada decisão
2. **Timestamps**: Use `date -Iseconds` consistentemente
3. **Commits granulares**: Um commit por feature completa
4. **Backup**: `git push` regularmente
5. **Logs estruturados**: Siga exatamente os templates

### ⚠️ Armadilhas Comuns

1. **Não pular RED phase**: Sempre verificar que teste falha
2. **Não misturar branches**: Uma abordagem por vez
3. **Não editar métricas manualmente**: Sempre via scripts
4. **Não ignorar falhas**: Se teste falha, registre e investigue

### 🔧 Troubleshooting

**Problema**: Teste não falha na fase RED
- **Solução**: Código já existe ou teste está incorreto. Deletar código e tentar novamente.

**Problema**: Coverage abaixo de 90%
- **Solução**: Gerar testes adicionais para branches não cobertas.

**Problema**: Mutmut muito lento
- **Solução**: Executar apenas ao final de todas features, não por feature.

---

## 📅 CRONOGRAMA SUGERIDO

| Dia | Atividade |
|-----|-----------|
| 1-2 | Setup + Feature 1 (AI-TDD) |
| 3-4 | Features 2-4 (AI-TDD) |
| 5-6 | Features 5-9 (AI-TDD) + Métricas |
| 7-8 | Features 1-4 (Conventional) |
| 9-10 | Features 5-9 (Conventional) + Métricas |
| 11 | CLI + Testes de Aceitação |
| 12 | Mutation Testing (ambas branches) |
| 13 | Análise Estatística |
| 14 | Escrita do relatório |

---

## ✅ CHECKLIST FINAL

Antes de considerar o experimento completo:

- [ ] Ambas branches têm TODAS as 9 features
- [ ] Todos os testes passam em ambas branches
- [ ] Coverage ≥ 90% em ambas
- [ ] Mutation testing executado em ambas
- [ ] Testes de aceitação manual executados em ambas
- [ ] Todos os logs de interação salvos
- [ ] Todas as métricas coletadas
- [ ] Script de análise executado
- [ ] Defeitos registrados (se houver)
- [ ] Relatório comparativo gerado

---

**Boa sorte com o experimento! 🚀**
