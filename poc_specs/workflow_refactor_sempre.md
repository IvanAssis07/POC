# 🔄 Workflow AI-TDD: RED → GREEN → REFACTOR (SEMPRE)

## 🎯 Princípio Fundamental

**TDD Clássico tem 3 fases SEMPRE:**
1. **RED**: Escrever teste que falha
2. **GREEN**: Implementar código mínimo que passa
3. **REFACTOR**: Melhorar código (mesmo que seja "nenhuma mudança necessária")

---

## ✅ Por que SEMPRE executar REFACTOR?

### 1. **Consistência Metodológica**
- TDD genuíno é RED-GREEN-REFACTOR (ciclo completo)
- Pular refactor = não é TDD completo
- Processo sempre igual = rigor científico

### 2. **IA Detecta o que Humano Não Vê**
A IA pode identificar:
- 🔍 Duplicação sutil entre métodos
- 🔍 Nomes que poderiam ser mais claros
- 🔍 Violações de SOLID que você não percebeu
- 🔍 Complexidade ciclomática crescendo

### 3. **Métricas Completas**
- M3 (Refactoring) sempre registrado
- Dados consistentes entre todas as user stories
- Comparação justa entre AI-TDD e Conventional

### 4. **Menos Carga Cognitiva**
- Você NÃO decide "precisa refatorar?"
- Sempre executa o mesmo workflow
- IA decide se muda ou não

---

## 🔄 Ciclo Completo (por User Story)

```
User Story: "Accept nickel coin (5¢)"
│
├─ 🔴 FASE RED
│  ├─ Você → Test Agent: "Write test for accepting nickel"
│  ├─ Test Agent → Você: [Código do teste]
│  └─ python auto_log_cycle.py test accept-coins test_accept_nickel ai-tdd
│      └─ 🤖 Executa pytest, verifica FAIL, registra M1, M2
│
├─ 🟢 FASE GREEN  
│  ├─ Você → Implementation Agent: "Make test pass with minimal code"
│  ├─ Implementation Agent → Você: [Código mínimo]
│  └─ python auto_log_cycle.py implement accept-coins test_accept_nickel ai-tdd
│      └─ 🤖 Executa pytest, verifica PASS, registra M2
│      └─ 🤖 MOSTRA: "PRÓXIMO PASSO OBRIGATÓRIO: REFACTOR"
│
└─ ♻️  FASE REFACTOR (SEMPRE!)
   ├─ Você → Refactor Agent: "Analyze code and refactor if needed"
   ├─ Refactor Agent → Você: [Uma das duas respostas abaixo]
   │
   ├─ OPÇÃO A: "No refactoring needed - code is clean"
   │  └─ python auto_log_cycle.py refactor accept-coins test_accept_nickel ai-tdd
   │      └─ 🤖 Executa todos os testes, registra M3 = YES
   │      └─ 🤖 MOSTRA: "Refactor Done = YES (sem mudanças, código já limpo)"
   │
   └─ OPÇÃO B: "Refactoring recommended - [issues detected]"
      ├─ Refactor Agent sugere mudanças
      ├─ Você aplica mudanças
      └─ python auto_log_cycle.py refactor accept-coins test_accept_nickel ai-tdd
          └─ 🤖 Executa todos os testes, registra M3 = YES
          └─ 🤖 MOSTRA: "Refactor Done = YES (código melhorado)"
```

---

## 📊 Registro de M3 (Refactoring)

### Cenário 1: Refactor Agent diz "No refactoring needed"
```
M3: Refactoring Done = YES
Motivo: Fase foi executada, IA analisou, código já estava limpo
```

### Cenário 2: Refactor Agent refatora código
```
M3: Refactoring Done = YES
Motivo: Fase foi executada, IA melhorou código
```

### ⚠️ Cenário ERRADO (não fazer):
```
M3: Refactoring Done = NO
Motivo: Você pulou a fase REFACTOR
```

**Conclusão**: M3 será SEMPRE "YES" se você seguir o workflow corretamente!

---

## 🤖 Refactor Agent - Comportamento Atualizado

### Prompt para o Refactor Agent (SEMPRE o mesmo):

```
Analyze the current code and refactor if needed.
```

### Resposta do Refactor Agent:

#### **Opção A: Código já está limpo**
```
🔍 Refactor Analysis:

✅ No refactoring needed - code is clean.

Quality checks:
- ✅ No code duplication
- ✅ Functions are small and focused (<15 lines)
- ✅ Clear, meaningful names
- ✅ SOLID principles followed
- ✅ No complex conditionals
- ✅ Tests are readable and isolated

Recommendation: Proceed to next user story.
```

#### **Opção B: Problemas detectados**
```
🔍 Refactor Analysis:

⚠️ Refactoring recommended - issues detected:

Code smells detected:
1. Duplicated code: Lines 12-18 and 24-30 have similar logic
2. Magic number: 0.05 appears without constant

SOLID violations:
- Single Responsibility: VendingMachine doing validation AND balance management

Proposed refactorings:
1. Extract Method: Create validate_coin() for duplicated validation
2. Extract Constant: Create NICKEL_VALUE = 0.05
3. Extract Class: Create CoinValidator separate from VendingMachine

Impact: Reduces complexity, improves testability, follows SRP

Proceed with refactoring?
```

---

## 💡 Exemplo Prático Completo

### Feature: Accept Coins
### User Story 1: Accept nickel (5¢)

```bash
# 1. START (uma vez por feature)
python scripts/auto_log_cycle.py start accept-coins ai-tdd

# 2. RED
# Prompt: "Write test for: Accept nickel coin (5¢). Test must fail before implementation."
# [IA gera teste]
python scripts/auto_log_cycle.py test accept-coins test_accept_nickel ai-tdd
# Output: 🔴 RED: Teste falhou como esperado

# 3. GREEN
# Prompt: "Implement minimal code to make test_accept_nickel pass"
# [IA gera código mínimo]
python scripts/auto_log_cycle.py implement accept-coins test_accept_nickel ai-tdd
# Output: 🟢 GREEN: Teste passou
#         🎯 PRÓXIMO PASSO OBRIGATÓRIO: REFACTOR

# 4. REFACTOR (SEMPRE!)
# Prompt: "Analyze code and refactor if needed"
# [IA analisa]
# Resposta da IA: "✅ No refactoring needed - code is clean"
python scripts/auto_log_cycle.py refactor accept-coins test_accept_nickel ai-tdd
# Output: ♻️ REFACTOR: Todos os testes continuam verdes
#         ✅ Fase REFACTOR concluída
#         📝 Registrado como: Refactor Done = YES
#         💡 Nota: 'No refactoring needed' é NORMAL - código já estava limpo!
```

### User Story 2: Accept dime (10¢)

```bash
# Repetir passos 2-4 (RED → GREEN → REFACTOR)
# Desta vez, talvez IA detecte duplicação e sugira Extract Method

# RED
# Prompt: "Write test for: Accept dime coin (10¢)"
python scripts/auto_log_cycle.py test accept-coins test_accept_dime ai-tdd

# GREEN  
# Prompt: "Make test_accept_dime pass with minimal code"
python scripts/auto_log_cycle.py implement accept-coins test_accept_dime ai-tdd

# REFACTOR (SEMPRE!)
# Prompt: "Analyze code and refactor if needed"
# Resposta da IA: "⚠️ Refactoring recommended - duplicated validation logic"
# [IA sugere Extract Method]
# Você aplica mudanças
python scripts/auto_log_cycle.py refactor accept-coins test_accept_dime ai-tdd
```

### Finalizar Feature

```bash
# Após completar todas as user stories (nickel, dime, quarter, penny)
python scripts/auto_log_cycle.py end accept-coins ai-tdd
# Output: 📊 Resumo com métricas M4, M5, M6, M8, M9
```

---

## 📈 Impacto nas Métricas

### M3: Refactoring Done

**ANTES** (opcional):
```
Feature com 4 user stories:
- User Story 1: Refactor = NO (código simples, você pulou)
- User Story 2: Refactor = YES (viu duplicação)
- User Story 3: Refactor = NO (pulou)
- User Story 4: Refactor = YES (viu complexidade)
```
**Problema**: Inconsistente, dificulta análise

**AGORA** (sempre):
```
Feature com 4 user stories:
- User Story 1: Refactor = YES (IA disse "no refactoring needed")
- User Story 2: Refactor = YES (IA refatorou - extract method)
- User Story 3: Refactor = YES (IA disse "no refactoring needed")
- User Story 4: Refactor = YES (IA refatorou - extract class)
```
**Vantagem**: Processo consistente, IA sempre analisa

---

## 🎓 Resumo Executivo

| Aspecto | Approach Antiga (opcional) | Approach Nova (sempre) |
|---------|---------------------------|------------------------|
| **Consistência** | ❌ Variável (humano decide) | ✅ Sempre igual |
| **Rigor TDD** | ⚠️ Parcial (pula fase) | ✅ Completo (3 fases) |
| **Detecção de problemas** | ❌ Depende do humano ver | ✅ IA sempre analisa |
| **M3 (Refactoring)** | ⚠️ Valores mistos (YES/NO) | ✅ Sempre YES (consistente) |
| **Carga cognitiva** | ❌ Alta (decidir toda hora) | ✅ Baixa (sempre faz) |
| **Dados científicos** | ❌ Menos comparáveis | ✅ Mais confiáveis |

---

## ✅ Checklist por User Story

```
[ ] 🔴 RED: Teste criado e falhando
[ ] 🟢 GREEN: Código implementado, teste passando
[ ] ♻️  REFACTOR: IA analisou código (mudou ou disse "clean")
[ ] 📝 Métricas registradas (M1, M2, M3)
[ ] ✅ Commit feito
```

**NUNCA pule a fase REFACTOR!** Mesmo que código pareça bom para você, deixe a IA analisar. 🤖✨
