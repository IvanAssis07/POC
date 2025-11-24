# 🎯 Revisão Completa: Logs, Ciclo e Intervenções Humanas

## 📊 Sistema de Logs - Visão Geral

### Logs Totalmente Automáticos (Scripts gerenciam)

| Arquivo | Métrica | Quando é Criado/Atualizado | Quem Gerencia |
|---------|---------|---------------------------|---------------|
| `metrics/state_{branch}_{feature}.json` | Estado interno | `start`, `test`, `implement`, `refactor`, `end` | 🤖 Script |
| `metrics/fail_to_pass_tracking.csv` | M1, M2, M3 | `test`, `implement`, `refactor` | 🤖 Script |
| `metrics/coverage_{branch}_{feature}.json` | M4, M5 | `end` | 🤖 Script |
| `metrics/complexity_{branch}_{feature}.json` | M6 | `end` | 🤖 Script |
| `logs/time_{branch}.log` | M8 | `start`, todos os comandos, `end` | 🤖 Script |

### Logs Semi-Automáticos (Template criado, humano preenche)

| Arquivo | Métrica | Template Criado | Humano Preenche |
|---------|---------|-----------------|-----------------|
| `logs/interactions_{branch}_{feature}.md` | M9 + Contexto | 🤖 `start` | 👤 Após cada prompt à IA |

---

## 🔄 AI-TDD: Ciclo Completo com Intervenções Humanas

### 📋 Legenda:
- 👤 **[HUMANO]** - Ação manual necessária
- 🤖 **[AUTO]** - Automático (script executa)
- 💬 **[IA]** - Inteligência Artificial responde

---

### 🏁 INÍCIO DA FEATURE (uma vez)

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando:                                │
│    $ python scripts/auto_log_cycle.py start accept-coins ai-tdd │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script cria automaticamente:                       │
│    ✅ metrics/state_ai-tdd_accept-coins.json                 │
│    ✅ logs/interactions_ai-tdd_accept-coins.md (template)    │
│    ✅ logs/time_ai-tdd.log (registra timestamp START)        │
└─────────────────────────────────────────────────────────────┘
```

---

### 🔴 FASE RED (para cada User Story)

#### Exemplo: User Story 1 - "Accept nickel coin (5¢)"

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Abrir Copilot Chat e escrever prompt:            │
│                                                              │
│    "Write test for: Accept nickel coin (5¢).                │
│     Test must fail before implementation."                   │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 💬 [IA - Test Agent] Gera código do teste:                   │
│                                                              │
│    def test_accept_nickel():                                 │
│        machine = VendingMachine()                            │
│        machine.insert_coin("nickel")                         │
│        assert machine.balance == 0.05                        │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Revisar código gerado pela IA                    │
│    ❓ Perguntar a si mesmo:                                  │
│       - Teste está correto?                                  │
│       - Testa apenas UMA coisa (user story)?                 │
│       - Nome é claro?                                        │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Copiar código para arquivo:                      │
│    Criar/editar: tests/test_vending_machine.py              │
│    Colar código do teste                                     │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando:                                │
│    $ python scripts/auto_log_cycle.py test accept-coins \   │
│      test_accept_nickel ai-tdd                               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script executa AUTOMATICAMENTE:                    │
│    1. pytest tests/ -k test_accept_nickel                    │
│    2. Analisa saída:                                         │
│       - Compilou? → M1: Test Correctness                     │
│       - Falhou? → M2: RED status = FAIL ✅                   │
│    3. Atualiza:                                              │
│       - metrics/state_ai-tdd_accept-coins.json               │
│       - metrics/fail_to_pass_tracking.csv                    │
│       - logs/time_ai-tdd.log                                 │
│    4. Mostra resultado no terminal:                          │
│       ✅ Teste compilou corretamente                         │
│       🔴 RED: Teste falhou como esperado                     │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Registrar interação manualmente:                 │
│    Abrir: logs/interactions_ai-tdd_accept-coins.md          │
│    Adicionar seção:                                          │
│                                                              │
│    ### Interação 1 - [timestamp] - TEST                      │
│    **Prompt**:                                               │
│    ```                                                       │
│    Write test for: Accept nickel coin (5¢)...               │
│    ```                                                       │
│    **Resposta**:                                             │
│    ```python                                                 │
│    def test_accept_nickel(): ...                             │
│    ```                                                       │
└─────────────────────────────────────────────────────────────┘
```

---

### 🟢 FASE GREEN (continuação da mesma User Story)

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Escrever prompt no Copilot Chat:                 │
│                                                              │
│    "Implement minimal code to make test_accept_nickel pass" │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 💬 [IA - Implementation Agent] Gera código MÍNIMO:           │
│                                                              │
│    class VendingMachine:                                     │
│        def __init__(self):                                   │
│            self.balance = 0                                  │
│                                                              │
│        def insert_coin(self, coin_type):                     │
│            if coin_type == "nickel":                         │
│                self.balance = 0.05                           │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Revisar código gerado                            │
│    ❓ Perguntar:                                             │
│       - Código é MÍNIMO? (não faz mais que o necessário)     │
│       - Resolve apenas o teste atual?                        │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Copiar código para arquivo:                      │
│    Criar/editar: src/domain/vending_machine.py              │
│    Colar código de produção                                  │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando:                                │
│    $ python scripts/auto_log_cycle.py implement accept-coins \│
│      test_accept_nickel ai-tdd                               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script executa AUTOMATICAMENTE:                    │
│    1. pytest tests/ -k test_accept_nickel                    │
│    2. Analisa saída:                                         │
│       - Passou? → M2: GREEN status = PASS ✅                 │
│    3. Atualiza:                                              │
│       - metrics/state_ai-tdd_accept-coins.json               │
│       - metrics/fail_to_pass_tracking.csv                    │
│       - logs/time_ai-tdd.log                                 │
│    4. Mostra resultado + PRÓXIMO PASSO:                      │
│       🟢 GREEN: Teste passou                                 │
│       ════════════════════════════════════════              │
│       🎯 PRÓXIMO PASSO OBRIGATÓRIO: REFACTOR                 │
│       ════════════════════════════════════════              │
│       Execute: python scripts/auto_log_cycle.py refactor ... │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Registrar interação manualmente:                 │
│    Adicionar em logs/interactions_ai-tdd_accept-coins.md:   │
│                                                              │
│    ### Interação 2 - [timestamp] - IMPLEMENTATION            │
│    **Prompt**: "Implement minimal code..."                   │
│    **Resposta**: ```python\nclass VendingMachine: ...```    │
└─────────────────────────────────────────────────────────────┘
```

---

### ♻️ FASE REFACTOR (SEMPRE - mesmo se código estiver limpo)

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Escrever prompt no Copilot Chat:                 │
│                                                              │
│    "Analyze code and refactor if needed"                     │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 💬 [IA - Refactor Agent] Analisa código                      │
│                                                              │
│    OPÇÃO A - Código limpo:                                   │
│    "✅ No refactoring needed - code is clean"                │
│                                                              │
│    OPÇÃO B - Problemas detectados:                           │
│    "⚠️ Refactoring recommended:                              │
│     - Duplicated code at lines X-Y                           │
│     - Extract method: validate_coin()                        │
│     [Sugestões de código refatorado]"                        │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Revisar análise da IA                            │
│    ❓ Se IA sugeriu mudanças:                                │
│       - Concordo com a refatoração?                          │
│       - Mudanças melhoram o código?                          │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Aplicar mudanças (SE HOUVER):                    │
│    - Se IA disse "no refactoring needed" → NÃO fazer nada   │
│    - Se IA sugeriu mudanças → Copiar código refatorado      │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando (SEMPRE, mesmo sem mudanças):   │
│    $ python scripts/auto_log_cycle.py refactor accept-coins \│
│      test_accept_nickel ai-tdd                               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script executa AUTOMATICAMENTE:                    │
│    1. pytest tests/ (TODOS os testes, não só um)             │
│    2. Verifica se tudo ainda passa (Green mantido)           │
│    3. Atualiza:                                              │
│       - metrics/state_ai-tdd_accept-coins.json               │
│       - metrics/fail_to_pass_tracking.csv (M3 = YES)         │
│       - logs/time_ai-tdd.log                                 │
│    4. Mostra resultado:                                      │
│       ♻️ REFACTOR: Todos os testes continuam verdes          │
│       ✅ Fase REFACTOR concluída                             │
│       📝 Registrado como: Refactor Done = YES                │
│       💡 Nota: "No refactoring needed" é NORMAL!             │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Registrar interação manualmente:                 │
│    Adicionar em logs/interactions_ai-tdd_accept-coins.md:   │
│                                                              │
│    ### Interação 3 - [timestamp] - REFACTOR                  │
│    **Prompt**: "Analyze code and refactor if needed"         │
│    **Resposta**: "✅ No refactoring needed..." OU mudanças   │
└─────────────────────────────────────────────────────────────┘
```

---

### 🔁 REPETIR para próximas User Stories

```
User Story 2: Accept dime (10¢)
├─ Repetir: RED → GREEN → REFACTOR
├─ 👤 [HUMANO] Prompts à IA
├─ 👤 [HUMANO] Executar scripts
└─ 👤 [HUMANO] Registrar em interactions.md

User Story 3: Accept quarter (25¢)
├─ Repetir: RED → GREEN → REFACTOR
...

User Story N: Reject penny (1¢)
└─ Repetir: RED → GREEN → REFACTOR
```

---

### 🏁 FIM DA FEATURE (uma vez)

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando:                                │
│    $ python scripts/auto_log_cycle.py end accept-coins ai-tdd│
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script executa AUTOMATICAMENTE:                    │
│    1. Finaliza timer (M8: Tempo total)                       │
│    2. pytest --cov=src --cov-report=json                     │
│       → Gera metrics/coverage_ai-tdd_accept-coins.json       │
│       → Calcula M4 (line coverage), M5 (branch coverage)     │
│    3. radon cc src/ -j                                       │
│       → Gera metrics/complexity_ai-tdd_accept-coins.json     │
│       → Calcula M6 (complexidade ciclomática)                │
│    4. Conta interações em logs/interactions_*.md             │
│       → Calcula M9 (número de prompts)                       │
│    5. Gera relatório consolidado no terminal                 │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Terminal mostra resumo:                            │
│                                                              │
│    ✅ Feature 'accept-coins' concluída!                      │
│    📊 Resumo:                                                │
│      - Interações com IA: 12                                 │
│      - Testes criados: 4                                     │
│      - Fail-to-Pass Rate: 100.0%                             │
│      - Coverage (line): 95.2%                                │
│      - Coverage (branch): 87.5%                              │
│      - Complexidade média: 3.2                               │
│      - Tempo total: 45.3 min                                 │
└─────────────────────────────────────────────────────────────┘
```

---

## 🏗️ CONVENTIONAL: Ciclo Completo com Intervenções Humanas

### 🏁 INÍCIO DA FEATURE

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando:                                │
│    $ python scripts/auto_log_conventional.py start \         │
│      accept-coins conventional                               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script cria automaticamente:                       │
│    ✅ metrics/state_conventional_accept-coins.json           │
│    ✅ logs/interactions_conventional_accept-coins.md         │
│    ✅ logs/time_conventional.log (timestamp START)           │
└─────────────────────────────────────────────────────────────┘
```

---

### 💻 FASE: IMPLEMENTAÇÃO (CODE-FIRST)

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Escrever prompt no Copilot Chat:                 │
│                                                              │
│    "Implement complete 'Accept Coins' feature.               │
│     Must accept nickel (5¢), dime (10¢), quarter (25¢)      │
│     and reject penny (1¢)."                                  │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 💬 [IA - Conventional Agent] Gera código COMPLETO:           │
│                                                              │
│    class VendingMachine:                                     │
│        VALID_COINS = {                                       │
│            "nickel": 0.05,                                   │
│            "dime": 0.10,                                     │
│            "quarter": 0.25                                   │
│        }                                                     │
│        def __init__(self): ...                               │
│        def insert_coin(self, coin_type): ...                 │
│        def get_balance(self): ...                            │
│        [Implementação completa de TODAS as user stories]     │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Revisar código gerado                            │
│    ❓ Perguntar:                                             │
│       - Implementa TODAS as user stories?                    │
│       - Código está completo e funcional?                    │
│       - Sem testes (vêm depois no Conventional)              │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Copiar código para arquivos:                     │
│    Criar estrutura completa:                                 │
│    - src/domain/vending_machine.py                           │
│    - src/domain/coin_validator.py (se IA criou)             │
│    - ... (outros arquivos gerados)                           │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando:                                │
│    $ python scripts/auto_log_conventional.py implement \     │
│      accept-coins conventional                               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script registra AUTOMATICAMENTE:                   │
│    1. Timestamp da implementação                             │
│    2. Incrementa contador de interações (M9)                 │
│    3. Atualiza metrics/state_conventional_accept-coins.json  │
│    4. Atualiza logs/time_conventional.log                    │
│    5. Mostra próximo passo:                                  │
│       💻 Implementação registrada!                           │
│       🎯 PRÓXIMO PASSO: Gerar testes                         │
│       Execute: python scripts/auto_log_conventional.py test ..│
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Registrar interação manualmente:                 │
│    Abrir: logs/interactions_conventional_accept-coins.md    │
│    Adicionar:                                                │
│    ### Interação 1 - [timestamp] - IMPLEMENTATION            │
│    **Prompt**: "Implement complete 'Accept Coins'..."        │
│    **Resposta**: ```python\nclass VendingMachine: ...```    │
└─────────────────────────────────────────────────────────────┘
```

---

### 🧪 FASE: CRIAÇÃO DE TESTES (TEST-AFTER)

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Escrever prompt no Copilot Chat:                 │
│                                                              │
│    "Generate comprehensive tests for 'Accept Coins' feature. │
│     Cover all scenarios: accept valid coins, reject penny."  │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 💬 [IA - Conventional Agent] Gera TODOS os testes:           │
│                                                              │
│    def test_accept_nickel(): ...                             │
│    def test_accept_dime(): ...                               │
│    def test_accept_quarter(): ...                            │
│    def test_reject_penny(): ...                              │
│    def test_balance_accumulation(): ...                      │
│    [Suite completa de testes]                                │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Revisar testes gerados                           │
│    ❓ Perguntar:                                             │
│       - Cobrem todas as user stories?                        │
│       - Testes são completos e corretos?                     │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Copiar testes para arquivo:                      │
│    Criar: tests/test_vending_machine.py                     │
│    Colar TODOS os testes gerados                             │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando:                                │
│    $ python scripts/auto_log_conventional.py test \          │
│      accept-coins conventional                               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script executa AUTOMATICAMENTE:                    │
│    1. pytest tests/ -v                                       │
│    2. Analisa saída:                                         │
│       - Testes compilam? → M1: Test Correctness              │
│       - Testes passam? → Status (esperado: PASS)             │
│    3. Atualiza:                                              │
│       - metrics/state_conventional_accept-coins.json         │
│       - metrics/fail_to_pass_tracking.csv                    │
│       - logs/time_conventional.log                           │
│    4. Mostra resultado:                                      │
│       ✅ M1: Test Correctness = YES                          │
│       🟢 Testes PASSARAM (esperado - código já existe)       │
│       🎯 PRÓXIMO PASSO: Finalizar feature                    │
│       Execute: python scripts/auto_log_conventional.py end ..│
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Registrar interação manualmente:                 │
│    Adicionar em logs/interactions_conventional_accept-coins.md:│
│    ### Interação 2 - [timestamp] - TEST_CREATION             │
│    **Prompt**: "Generate comprehensive tests..."             │
│    **Resposta**: ```python\ndef test_accept_nickel(): ...``` │
└─────────────────────────────────────────────────────────────┘
```

---

### 🏁 FIM DA FEATURE

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 [HUMANO] Executar comando:                                │
│    $ python scripts/auto_log_conventional.py end \           │
│      accept-coins conventional                               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Script executa AUTOMATICAMENTE:                    │
│    1. Finaliza timer (M8: Tempo total)                       │
│    2. pytest --cov=src --cov-report=json                     │
│       → M4, M5 (cobertura)                                   │
│    3. radon cc src/ -j                                       │
│       → M6 (complexidade)                                    │
│    4. Conta interações → M9                                  │
│    5. Gera relatório consolidado                             │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ 🤖 [AUTO] Terminal mostra resumo:                            │
│                                                              │
│    ✅ Feature 'accept-coins' concluída!                      │
│    📊 Resumo:                                                │
│      - Workflow: CONVENTIONAL (Code-First)                   │
│      - Interações com IA: 2                                  │
│      - Test Correctness: YES                                 │
│      - Status dos testes: PASS                               │
│      - Tempo total: 25.1 min                                 │
│      - Coverage: 92.3%                                       │
│      - Complexidade: 4.1                                     │
└─────────────────────────────────────────────────────────────┘
```

---

## 📂 Estrutura de Arquivos de Log

```
📁 POC_1/
├── 📁 metrics/
│   ├── state_ai-tdd_accept-coins.json           🤖 [AUTO]
│   ├── state_conventional_accept-coins.json      🤖 [AUTO]
│   ├── fail_to_pass_tracking.csv                 🤖 [AUTO]
│   ├── coverage_ai-tdd_accept-coins.json         🤖 [AUTO]
│   ├── coverage_conventional_accept-coins.json   🤖 [AUTO]
│   ├── complexity_ai-tdd_accept-coins.json       🤖 [AUTO]
│   └── complexity_conventional_accept-coins.json 🤖 [AUTO]
│
└── 📁 logs/
    ├── time_ai-tdd.log                           🤖 [AUTO]
    ├── time_conventional.log                     🤖 [AUTO]
    ├── interactions_ai-tdd_accept-coins.md       🤖 Template / 👤 Conteúdo
    ├── interactions_conventional_accept-coins.md 🤖 Template / 👤 Conteúdo
    └── ai_model.txt                              👤 [MANUAL - uma vez]
```

---

## 📊 Resumo de Intervenções Humanas

### AI-TDD (por User Story - ~4 user stories por feature)

| # | Ação | Fase | Frequência |
|---|------|------|------------|
| 1 | Escrever prompt para teste | RED | 1× por user story |
| 2 | Revisar teste gerado | RED | 1× por user story |
| 3 | Copiar teste para arquivo | RED | 1× por user story |
| 4 | Executar `auto_log_cycle.py test` | RED | 1× por user story |
| 5 | Registrar interação em .md | RED | 1× por user story |
| 6 | Escrever prompt para código | GREEN | 1× por user story |
| 7 | Revisar código gerado | GREEN | 1× por user story |
| 8 | Copiar código para arquivo | GREEN | 1× por user story |
| 9 | Executar `auto_log_cycle.py implement` | GREEN | 1× por user story |
| 10 | Registrar interação em .md | GREEN | 1× por user story |
| 11 | Escrever prompt para refactor | REFACTOR | 1× por user story |
| 12 | Revisar análise/mudanças da IA | REFACTOR | 1× por user story |
| 13 | Aplicar mudanças (se houver) | REFACTOR | 1× por user story |
| 14 | Executar `auto_log_cycle.py refactor` | REFACTOR | 1× por user story |
| 15 | Registrar interação em .md | REFACTOR | 1× por user story |
| 16 | Executar `auto_log_cycle.py start` | INÍCIO | 1× por feature |
| 17 | Executar `auto_log_cycle.py end` | FIM | 1× por feature |

**Total por user story**: ~15 ações manuais  
**Total por feature (4 user stories)**: ~62 ações manuais

---

### Conventional (por Feature completa)

| # | Ação | Fase | Frequência |
|---|------|------|------------|
| 1 | Executar `auto_log_conventional.py start` | INÍCIO | 1× por feature |
| 2 | Escrever prompt para implementação completa | CODE | 1× por feature |
| 3 | Revisar código gerado | CODE | 1× por feature |
| 4 | Copiar código para arquivos | CODE | 1× por feature |
| 5 | Executar `auto_log_conventional.py implement` | CODE | 1× por feature |
| 6 | Registrar interação em .md | CODE | 1× por feature |
| 7 | Escrever prompt para testes | TEST | 1× por feature |
| 8 | Revisar testes gerados | TEST | 1× por feature |
| 9 | Copiar testes para arquivo | TEST | 1× por feature |
| 10 | Executar `auto_log_conventional.py test` | TEST | 1× por feature |
| 11 | Registrar interação em .md | TEST | 1× por feature |
| 12 | Executar `auto_log_conventional.py end` | FIM | 1× por feature |

**Total por feature**: ~12 ações manuais

---

## 🎯 Comparação: Carga de Trabalho Manual

### Por Feature (exemplo: Accept Coins com 4 user stories)

| Workflow | Prompts à IA | Comandos Script | Edições em .md | Total Ações |
|----------|--------------|-----------------|----------------|-------------|
| **AI-TDD** | 12 (3 por US × 4 US) | 18 (start + 4×test + 4×implement + 4×refactor + end) | 12 | **~42** |
| **Conventional** | 2 (code + test) | 4 (start + implement + test + end) | 2 | **~8** |

**Observação**: AI-TDD tem **5× mais interações**, mas isso é INTENCIONAL:
- Ciclo incremental (user story por user story)
- Feedback constante (RED-GREEN-REFACTOR)
- Qualidade de código (refactor sempre)

---

## 💡 Dicas para Minimizar Esforço Manual

### 1. **Registro de Interações (.md)**

Atualmente você copia manualmente. **Opção futura** (POC II):
- Usar plugin do Copilot para capturar automaticamente
- Usar API do Copilot para logging direto

### 2. **Template de Prompts**

Criar arquivo com prompts padrão:

```bash
# prompts_ai-tdd.txt
TEST_PROMPT="Write test for: {user_story}. Test must fail before implementation."
IMPLEMENT_PROMPT="Implement minimal code to make {test_name} pass."
REFACTOR_PROMPT="Analyze code and refactor if needed."
```

Você só substitui `{user_story}` e `{test_name}`.

### 3. **Alias de Terminal**

```bash
# .bashrc ou .zshrc
alias tdd-test="python scripts/auto_log_cycle.py test"
alias tdd-impl="python scripts/auto_log_cycle.py implement"
alias tdd-refac="python scripts/auto_log_cycle.py refactor"
alias conv-start="python scripts/auto_log_conventional.py start"
```

Reduz digitação:
```bash
# Antes:
python scripts/auto_log_cycle.py test accept-coins test_accept_nickel ai-tdd

# Depois:
tdd-test accept-coins test_accept_nickel ai-tdd
```

---

## 🔍 Checklist de Verificação

### Antes de começar uma feature:

```
[ ] Ler user stories da feature em poc_specs/vending_machine_kata.md
[ ] Escolher modelo de IA e registrar em logs/ai_model.txt
[ ] Criar branch: git checkout -b feature/ai-tdd/accept-coins (ou conventional)
[ ] Executar: python scripts/auto_log_cycle.py start ... (ou auto_log_conventional.py)
[ ] Verificar que arquivos foram criados em metrics/ e logs/
```

### Durante cada ciclo (AI-TDD):

```
[ ] 🔴 RED: Prompt → Revisar → Copiar → Script test → Registrar .md
[ ] 🟢 GREEN: Prompt → Revisar → Copiar → Script implement → Registrar .md
[ ] ♻️ REFACTOR: Prompt → Revisar → Aplicar (se houver) → Script refactor → Registrar .md
[ ] Commit: git commit -m "[AI-TDD] feat: {user_story}"
```

### Ao finalizar feature:

```
[ ] Executar: python scripts/auto_log_cycle.py end ...
[ ] Verificar relatório no terminal
[ ] Verificar arquivos gerados em metrics/
[ ] Commit final: git commit -m "[AI-TDD] feat: complete accept-coins"
[ ] Merge para main (opcional, pode fazer depois de todas as features)
```

---

**Este documento é sua REFERÊNCIA MASTER para execução do experimento!** 📘✨
