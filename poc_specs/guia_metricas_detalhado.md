# 📊 Guia Completo de Métricas - POC1

## Objetivo

Este documento explica **TODAS** as métricas coletadas, **QUANDO** coletar cada uma, e **POR QUE** nesse momento específico.

---

## 🎯 Resumo Executivo

| Métrica | Quando | Automação | Ferramenta | Referência |
|---------|--------|-----------|------------|------------|
| **M1** Test Correctness | ⚡ Cada ciclo | ❌ Manual | Observação | Yuan et al. (2024) |
| **M2** Fail-to-Pass | ⚡ Cada ciclo | ❌ Manual | pytest + log | Ahmed et al. (2024) |
| **M3** Refactoring Done | ⚡ Cada ciclo | ❌ Manual | Auto-relato | Beck (2003) |
| **M4** Line Coverage | 📊 Por feature | ✅ Script | pytest-cov | Nagappan et al. (2008) |
| **M5** Branch Coverage | 📊 Por feature | ✅ Script | pytest-cov | Nagappan et al. (2008) |
| **M6** Complexidade | 📊 Por feature | ✅ Script | radon | Janzen & Saiedian (2006) |
| **M7** Mutation Score | 🎯 Final | ✅ Script | mutmut | Madeyski (2010) |
| **M8** Tempo Total | 🎯 Final | ✅ Script | logs + Python | Nagappan et al. (2008) |
| **M9** Num Prompts | 🎯 Final | ✅ Script | logs + Python | Exploratória |
| **M10** Razão LOC | 🎯 Final | ✅ Script | cloc | Beck (2003) |
| **M11** Defeitos | 🎯 Final | ❌ Manual | Checklist | Nagappan et al. (2008) |

**Legenda de Quando**:
- ⚡ **Imediato**: Durante cada ciclo TDD (não pode reconstruir depois)
- 📊 **Intermediário**: Após completar uma feature
- 🎯 **Final**: Após TODAS as 9 features

---

## ⚡ NÍVEL 1: Métricas Imediatas (Coleta Manual Obrigatória)

### M1: Test Correctness Rate

**O QUE MEDE**: IA gerou teste que compila e executa corretamente na primeira tentativa?

**POR QUE IMPORTANTE**:
- Literatura (Yuan et al., 2024) mostra que **57.9%** dos testes gerados por ChatGPT **falham na compilação**
- 17.3% falham na execução
- Apenas **~25%** funcionam de primeira
- Mede **qualidade da geração de código pela IA**

**QUANDO COLETAR**: IMEDIATAMENTE após IA gerar código de teste

**PROCEDIMENTO**:
1. IA gera código de teste
2. Você TENTA executar: `pytest tests/domain/test_X.py::test_Y -v`
3. **SIM**: Compila + executa (mesmo que falhe) → `YES`
4. **NÃO**: Erro de sintaxe, import, método inexistente → `NO`

**EXEMPLOS DE `NO`**:
```python
# IA gerou (ERRADO):
from src.domain.vending_machine import VendingMachine, reject_coin  # método não existe

def test_reject_penny():
    machine = VendingMachine()
    result = machine.reject_coin("penny")  # AttributeError!
```

**ONDE SALVAR**: `metrics/fail_to_pass_tracking.csv` (coluna `test_correct_first_try`)

**META**: ≥70% (superar literatura)

---

### M2: Fail-to-Pass Rate (RED→GREEN)

**O QUE MEDE**: Teste seguiu o ciclo TDD correto?
- **RED**: Falhou antes de implementar (como esperado)
- **GREEN**: Passou após implementar

**POR QUE IMPORTANTE**:
- Literatura (Ahmed et al., 2024): Métrica **padrão-ouro** para validar Auto-TDD
- Prova que teste **detecta ausência da funcionalidade**
- Se teste passa imediatamente → teste não testa nada (inútil)

**QUANDO COLETAR**: 
- **Parte 1 (RED)**: Após gerar teste, ANTES de implementar
- **Parte 2 (GREEN)**: Após implementar código mínimo

**PROCEDIMENTO**:
```bash
# FASE RED
pytest tests/domain/test_X.py::test_Y -v
# Espera: FAILED ❌

# Registrar: red_status = FAIL

# FASE GREEN (após implementar)
pytest tests/domain/test_X.py::test_Y -v
# Espera: PASSED ✅

# Registrar: green_status = PASS
```

**CASOS PROBLEMÁTICOS**:
- RED=PASS → Teste passou sem implementação (RUIM! Teste não funciona)
- GREEN=FAIL → Implementação não funcionou (bug ou teste errado)

**ONDE SALVAR**: `metrics/fail_to_pass_tracking.csv` (colunas `red_status`, `green_status`)

**META**: ≥90% dos testes seguem RED→GREEN

**FÓRMULA**:
```
Fail-to-Pass Rate = (testes_com_RED_correto / total_testes) × 100
```

---

### M3: Refactoring Done

**O QUE MEDE**: Você executou a fase de refatoração do ciclo TDD?

**POR QUE IMPORTANTE**:
- TDD é **Red-Green-REFACTOR** (3 fases)
- Refatoração: melhorar código mantendo testes verdes
- Mede **aderência ao ciclo completo**

**QUANDO COLETAR**: Após fase GREEN

**PROCEDIMENTO**:
1. Código passou no teste (GREEN ✅)
2. Você vê duplicação, nomes ruins, ou código feio?
3. **SIM**: Refatorou → `YES`
4. **NÃO**: Código já está bom ou pulou refatoração → `NO`

**EXEMPLOS DE REFATORAÇÃO**:
```python
# ANTES (funciona mas está feio):
def insert_coin(self, coin):
    if coin == "nickel":
        self.balance = self.balance + 0.05
    elif coin == "dime":
        self.balance = self.balance + 0.10
    # ...

# DEPOIS (refatorado):
COIN_VALUES = {"nickel": 0.05, "dime": 0.10, "quarter": 0.25}

def insert_coin(self, coin):
    self.balance += COIN_VALUES.get(coin, 0)
```

**ONDE SALVAR**: `metrics/fail_to_pass_tracking.csv` (coluna `refactor_done`)

**NÃO É OBRIGATÓRIO**: Nem todo ciclo precisa de refatoração

---

### 🤖 Script Helper: `log_tdd_cycle.sh`

Para facilitar registro das M1-M3, use:

```bash
./scripts/log_tdd_cycle.sh accept-coins test_accept_nickel ai-tdd
```

O script **PERGUNTA INTERATIVAMENTE**:
- Teste compilou primeira vez? (M1)
- Teste falhou antes de implementar? (M2-RED)
- Teste passou após implementar? (M2-GREEN)
- Você refatorou? (M3)

E registra tudo no CSV automaticamente.

---

## 📊 NÍVEL 2: Métricas por Feature (Semi-Automatizadas)

### M4: Line Coverage

**O QUE MEDE**: % de linhas de código executadas pelos testes

**POR QUE IMPORTANTE**:
- Literatura (Nagappan et al., 2008): TDD gera alta cobertura naturalmente
- Meta padrão: **≥90%**
- Detecta código não testado

**QUANDO COLETAR**: Ao completar uma feature (ex: após finalizar "Accept Coins")

**PROCEDIMENTO**:
```bash
./scripts/collect_coverage.sh ai-tdd accept-coins
```

O script executa:
```bash
pytest --cov=src --cov-report=json --cov-report=term-missing
mv coverage.json metrics/coverage_ai-tdd_accept-coins.json
```

**INTERPRETAÇÃO**:
- 90-100%: Excelente ✅
- 80-89%: Bom, mas pode melhorar ⚠️
- <80%: Insuficiente ❌ (adicionar testes)

**ONDE SALVAR**: `metrics/coverage_{branch}_{feature}.json`

**POR QUE AGORA**: Snapshot ajuda ver evolução incremental

---

### M5: Branch Coverage

**O QUE MEDE**: % de caminhos lógicos (if/else) testados

**POR QUE IMPORTANTE**:
- **Mais rigoroso** que line coverage
- Vending Machine tem **muita lógica condicional** (estados)
- Detecta IFs não testados

**QUANDO COLETAR**: Junto com M4 (mesmo comando)

**PROCEDIMENTO**: Mesmo script `collect_coverage.sh` (já inclui `--cov-branch`)

**EXEMPLO**:
```python
def get_display(self):
    if self.balance > 0:  # Branch 1
        return f"${self.balance}"
    else:  # Branch 2
        return "INSERT COIN"
```

Line coverage: 100% (ambas linhas executadas)
Branch coverage: 50% se testar só uma condição

**META**: ≥85%

**ONDE SALVAR**: Mesmo JSON da M4

---

### M6: Complexidade Ciclomática

**O QUE MEDE**: Número de caminhos independentes no código

**POR QUE IMPORTANTE**:
- Literatura (Janzen & Saiedian, 2006): TDD reduz complexidade em **43%**
- Complexidade alta → mais bugs, difícil de manter
- Cada IF/ELIF/FOR/WHILE adiciona +1

**QUANDO COLETAR**: Ao completar feature

**PROCEDIMENTO**:
```bash
radon cc src/domain/ -a -s -j > metrics/complexity_ai-tdd_accept-coins.json
```

**INTERPRETAÇÃO**:
- **1-5**: Simples (verde) ✅
- **6-10**: Moderado (amarelo) ⚠️
- **11-20**: Complexo (laranja) 🟠
- **21+**: Muito complexo (vermelho) ❌ - refatorar urgente!

**EXEMPLO**:
```python
def calculate_change(self, amount):  # Complexidade = 1 (base)
    if amount > 0:  # +1 = 2
        if self.has_quarters():  # +1 = 3
            # usar quarters
        elif self.has_dimes():  # +1 = 4
            # usar dimes
        else:  # não adiciona
            return None
    return change  # Total: 4 (Simples)
```

**ONDE SALVAR**: `metrics/complexity_{branch}_{feature}.json`

**COMPARAÇÃO ESPERADA**: AI-TDD deve ter complexidade **menor** que Conventional

---

## 🎯 NÍVEL 3: Métricas Finais (Globais)

### M7: Mutation Score

**O QUE MEDE**: % de mutantes (bugs injetados) que os testes detectam

**POR QUE IMPORTANTE**:
- Literatura (Madeyski, 2010): **Melhor métrica** de qualidade de testes
- Cobertura alta ≠ testes bons
- Mutation Score detecta **testes fracos**

**QUANDO COLETAR**: APENAS ao final de TODAS as 9 features

**POR QUE APENAS NO FINAL**:
- ⏱️ **MUITO LENTO**: ~10-20 minutos de execução
- Precisa código completo (mutações no código inteiro)
- Rodar por feature desperdiça tempo

**PROCEDIMENTO**:
```bash
./scripts/run_mutation_tests.sh ai-tdd complete
```

O que `mutmut` faz:
1. Cria **mutantes** (cópias bugadas do código)
2. Executa testes contra cada mutante
3. Se teste **falha** → mutante "morto" ✅ (teste detectou bug)
4. Se teste **passa** → mutante "sobreviveu" ❌ (teste fraco)

**EXEMPLO**:
```python
# Código original:
if coin == "penny":
    reject()

# Mutante 1: Operador
if coin != "penny":  # Mudou ==
    reject()

# Mutante 2: Constante
if coin == "nickel":  # Mudou valor
    reject()

# Se testes não detectam → testes ruins!
```

**FÓRMULA**:
```
Mutation Score = (mutantes_mortos / total_mutantes) × 100
```

**META**: ≥80%

**ONDE SALVAR**: `metrics/mutmut_{branch}_complete.xml`

---

### M8: Tempo Total de Desenvolvimento

**O QUE MEDE**: Minutos gastos implementando (cronômetro)

**POR QUE IMPORTANTE**:
- Literatura (Nagappan et al., 2008): TDD aumenta **15-35%** tempo inicial
- Trade-off central: **Tempo vs Qualidade**
- Quer medir: AI-TDD é mais lento?

**QUANDO COLETAR**: Continuamente (mas calcular apenas no final)

**PROCEDIMENTO**:
```bash
# Ao iniciar feature:
echo "START: $(date -Iseconds)" >> logs/time_ai-tdd.log

# ... trabalho ...

# Ao terminar feature:
echo "END: $(date -Iseconds)" >> logs/time_ai-tdd.log
```

**CÁLCULO FINAL**:
```python
# Script Python lê logs/time_ai-tdd.log
# Soma diferenças entre START e END
# Total em minutos
```

**COMPARAÇÃO ESPERADA**: AI-TDD pode ser **25% mais lento** (aceitável se qualidade for muito superior)

**ONDE SALVAR**: `logs/time_{branch}.log` (acumulativo)

---

### M9: Número de Interações (Prompts)

**O QUE MEDE**: Quantas vezes você interagiu com a IA

**POR QUE IMPORTANTE**:
- Produtividade da IA (menos prompts = mais eficiente)
- TDD pode precisar **mais iterações** (RED→GREEN→REFACTOR)
- Métrica exploratória (sem base na literatura)

**QUANDO COLETAR**: Continuamente (registrar cada prompt)

**PROCEDIMENTO**:
Nos logs de interação (`logs/interactions_{branch}_{feature}.md`), use padrão:
```markdown
### Interação 1 - [10:30:00]
**Prompt**: ...

### Interação 2 - [10:35:00]
**Prompt**: ...
```

**CÁLCULO FINAL**:
```python
# Script conta linhas com "### Interação"
total = count("### Interação", logs)
```

**ONDE SALVAR**: Calculado dos arquivos em `logs/`

---

### M10: Razão LOC (Lines of Code)

**O QUE MEDE**: `LOC_Tests / LOC_Production`

**POR QUE IMPORTANTE**:
- Literatura (Beck, 2003): TDD típico tem 1:1 a 2:1
- AI pode ser **prolífica** (gerar muito código de teste)
- Indica esforço relativo em testes

**QUANDO COLETAR**: Ao final

**PROCEDIMENTO**:
```bash
# Instalar cloc (se necessário)
sudo apt install cloc

# Contar linhas (ignora comentários/branco)
cloc src/domain/ --json > loc_prod.json
cloc tests/domain/ --json > loc_test.json

# Script Python calcula razão
```

**INTERPRETAÇÃO**:
- **0.5:1**: Poucos testes (insuficiente)
- **1:1**: Equilibrado
- **2:1**: Muitos testes (comum em TDD)
- **3:1+**: Possivelmente excessivo

**ONDE SALVAR**: `metrics/loc_ratio_{branch}.json`

---

### M11: Densidade de Defeitos (Qualidade Externa)

**O QUE MEDE**: Bugs encontrados em testes de aceitação manual

**POR QUE IMPORTANTE**:
- Literatura (Nagappan et al., 2008): TDD reduz **40-90%** defeitos
- **MÉTRICA MAIS IMPORTANTE**: Sistema funciona corretamente?
- Valida se testes automatizados realmente garantem qualidade

**QUANDO COLETAR**: Ao final (após implementar TUDO)

**PROCEDIMENTO**:
1. Implementar CLI (interface completa)
2. Criar checklist de aceitação manual (baseado em `vending_machine_kata.md`)
3. Executar cenários manualmente em ambas implementações
4. Registrar defeitos encontrados

**CHECKLIST EXEMPLO**:
```markdown
## Cenário 1: Compra com troco exato
- [ ] Inserir 2 quarters → Display: $0.50
- [ ] SELECT CHIPS → Display: THANK YOU
- [ ] Verificar coin return → Vazio (sem troco)
```

**REGISTRO DE DEFEITOS**:
```csv
scenario,expected,actual,severity,branch,timestamp
buy_chips_exact,"THANK YOU","PRICE $0.50",HIGH,conventional,2025-11-23T15:00
return_coins_empty,"INSERT COIN","$0.00",MEDIUM,ai-tdd,2025-11-23T15:15
```

**FÓRMULA**:
```
Densidade = (total_defeitos / KLOC) × 1000
```

**ONDE SALVAR**: `metrics/defects_{branch}.csv`

**COMPARAÇÃO ESPERADA**: AI-TDD deve ter **50%+ menos defeitos** que Conventional

---

## 🔄 WORKFLOW DE COLETA

### Durante Implementação (Feature 1: Accept Coins)

```
┌─ Ciclo 1: test_accept_nickel ─────────────────────┐
│                                                     │
│ 1. IA gera teste                                   │
│    ├─ Executar teste                               │
│    └─ 📝 M1: Compilou? (YES/NO)                    │
│                                                     │
│ 2. RED Phase                                       │
│    ├─ pytest test_accept_nickel                    │
│    └─ 📝 M2: FAIL? (esperado)                      │
│                                                     │
│ 3. GREEN Phase                                     │
│    ├─ IA implementa código                         │
│    ├─ pytest test_accept_nickel                    │
│    └─ 📝 M2: PASS? (esperado)                      │
│                                                     │
│ 4. REFACTOR Phase (opcional)                       │
│    └─ 📝 M3: Refatorou? (YES/NO)                   │
│                                                     │
│ ✅ Registrar tudo via ./scripts/log_tdd_cycle.sh  │
└─────────────────────────────────────────────────────┘
          ↓ (repetir para test_reject_penny, etc.)
┌─ Feature Accept Coins Completa ───────────────────┐
│                                                     │
│ 🤖 ./scripts/collect_coverage.sh ai-tdd accept-coins│
│    └─ 📊 M4: Line Coverage                         │
│    └─ 📊 M5: Branch Coverage                       │
│                                                     │
│ 🤖 radon cc src/domain/ -j > complexity.json      │
│    └─ 📊 M6: Complexidade Ciclomática              │
│                                                     │
└─────────────────────────────────────────────────────┘
          ↓ (repetir para features 2-9)
┌─ TODAS Features Completas ────────────────────────┐
│                                                     │
│ 🤖 ./scripts/run_mutation_tests.sh ai-tdd complete│
│    └─ 🎯 M7: Mutation Score (~20min)               │
│                                                     │
│ 🤖 python scripts/analyze_metrics.py --branch ai-tdd│
│    └─ 🎯 M8: Tempo Total                           │
│    └─ 🎯 M9: Num Prompts                           │
│    └─ 🎯 M10: Razão LOC                            │
│                                                     │
│ 📝 Executar testes de aceitação manual            │
│    └─ 🎯 M11: Defeitos                             │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## ⚠️ ERROS COMUNS A EVITAR

### ❌ Erro 1: "Vou coletar tudo no final"
**Problema**: M1, M2, M3 **IMPOSSÍVEL reconstruir**
**Solução**: Registrar IMEDIATAMENTE durante cada ciclo

### ❌ Erro 2: "Teste passou, mas vou registrar como RED"
**Problema**: Contamina dados (fraude científica)
**Solução**: Seja HONESTO. Se teste passou imediatamente, registre `red_status=PASS` (e investigue por quê)

### ❌ Erro 3: "Vou rodar mutation testing a cada feature"
**Problema**: Desperdiça 2-3 horas (10min × 9 features × 2 branches)
**Solução**: Executar APENAS ao final

### ❌ Erro 4: "Não preciso registrar prompts"
**Problema**: M9 fica impossível de calcular
**Solução**: Use template de logs estruturado

---

## 📈 ANÁLISE FINAL

Ao completar ambas branches, execute:

```bash
python scripts/analyze_metrics.py --compare
```

Saída esperada:
```
📊 COMPARAÇÃO DE MÉTRICAS
==================================================
Branch         | AI-TDD  | Conventional | Diff %
==================================================
Avg Coverage   | 94.2%   | 88.5%       | +6.4%
Avg Complexity | 4.1     | 6.8         | -39.7%
Mutation Score | 83%     | 71%         | +16.9%
Total Time (min)| 180    | 140         | +28.6%
Num Prompts    | 45      | 32          | +40.6%
Defeitos       | 2       | 5           | -60.0%
==================================================
```

---

## 📚 REFERÊNCIAS

- Ahmed et al. (2024): TDD-Bench Verified (Fail-to-Pass)
- Beck (2003): Test-Driven Development (Refatoração)
- Janzen & Saiedian (2006): TDD e Complexidade
- Madeyski (2010): Mutation Testing
- Nagappan et al. (2008): TDD na Microsoft/IBM
- Yuan et al. (2024): ChatGPT Test Generation

---

**ÚLTIMA ATUALIZAÇÃO**: 23 de Novembro de 2025
