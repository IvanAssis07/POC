# 📊 Sumário Executivo - Revisão Metodológica POC1

## Para: Ivan Vilaça de Assis
## Data: 23 de Novembro de 2025
## Assunto: Análise de Rigor Científico e Recomendações para Execução

---

## ✅ AVALIAÇÃO GERAL

Sua proposta de POC possui **fundação teórica sólida** e alinhamento correto com a literatura. A estrutura experimental está bem delineada, mas requer **refinamentos metodológicos** para garantir rigor científico.

**Nota Geral**: 8/10 (Muito Bom - com ajustes necessários)

---

## 🎯 PONTOS FORTES IDENTIFICADOS

### 1. Base Teórica Robusta
✅ Revisão bibliográfica bem fundamentada (Beck, Nagappan, Fucci, etc.)  
✅ Identificação correta da lacuna de pesquisa (barreira humana vs. assistência IA)  
✅ Métricas alinhadas com literatura (Mutation Score, Fail-to-Pass, etc.)

### 2. Design Experimental
✅ Comparação controlada (mesmo modelo de IA, mesma linguagem)  
✅ Variável independente clara (metodologia: AI-TDD vs Conventional)  
✅ Sistema não-trivial (Vending Machine com lógica de negócio real)

### 3. Escolha Tecnológica
✅ Python é adequado para o tempo disponível  
✅ Ecossistema de testes maduro (pytest, mutmut)  
✅ IA tem alta proficiência na linguagem

---

## ⚠️ PONTOS QUE PRECISAVAM DE AJUSTE (AGORA CORRIGIDOS)

### 1. ~~Falta de Protocolo Experimental Detalhado~~ ✅ RESOLVIDO
**Problema Original**: Não havia procedimento passo-a-passo reproduzível  
**Solução Implementada**: Criado `protocolo_experimental.md` com:
- Definição de variáveis dependentes/independentes
- Protocolo de coleta para cada métrica
- Instruções de instrumentação
- Análise de ameaças à validade

### 2. ~~Ausência de Sistema de Logging Estruturado~~ ✅ RESOLVIDO
**Problema Original**: Como registrar interações de forma consistente?  
**Solução Implementada**: 
- Templates de logs em `logs/`
- Scripts de coleta automatizados
- CSVs estruturados para Fail-to-Pass e defeitos

### 3. ~~Métricas Definidas mas sem Instrumentação~~ ✅ RESOLVIDO
**Problema Original**: KPIs listados mas sem plano de como coletar  
**Solução Implementada**:
- Scripts em `scripts/` para automação
- Configurações em `pytest.ini` e `pyproject.toml`
- Pipeline de análise com `analyze_metrics.py`

---

## 🔬 RECOMENDAÇÕES METODOLÓGICAS CRÍTICAS

### 1. Ordem de Implementação (Evitar Viés)

**Problema**: Você será o único desenvolvedor em ambas abordagens. Fazer AI-TDD primeiro pode "contaminar" a abordagem Conventional com conhecimento prévio do problema.

**Recomendações**:

**OPÇÃO A** (Ideal): Alternar features entre abordagens
```
Feature 1 (Accept Coins):     AI-TDD
Feature 2 (Select Product):   Conventional
Feature 3 (Make Change):      AI-TDD
Feature 4 (Return Coins):     Conventional
...
```

**OPÇÃO B** (Mais simples): Fazer uma abordagem completa, depois a outra
- Pró: Mais organizado, menos context switching
- Contra: Viés de aprendizado (segunda implementação será mais rápida)
- **Mitigação**: Documentar explicitamente no relatório que isso é uma ameaça à validade interna

**Escolha**: Opção B com mitigação documentada (dado o tempo limitado)

### 2. Granularidade da Coleta de Fail-to-Pass

**CRÍTICO**: A métrica Fail-to-Pass (Ahmed et al., 2024) é seu **diferencial científico** para AI-TDD.

**Protocolo Rigoroso**:
Para CADA ciclo Red-Green-Refactor:

1. **Antes de escrever código** (RED):
   ```bash
   pytest tests/domain/test_feature.py::test_X -v
   # Screenshot ou copiar output mostrando FAILED
   ```

2. **Após implementação** (GREEN):
   ```bash
   pytest tests/domain/test_feature.py::test_X -v
   # Screenshot ou copiar output mostrando PASSED
   ```

3. **Registrar imediatamente** em `fail_to_pass_tracking.csv`

**Por que é importante**: Se você não registrar que o teste FALHOU antes, não poderá usar essa métrica no relatório.

### 3. Análise Estatística (POC II)

Com apenas **um sistema** (POC I), você terá:
- n=1 para cada feature (sem replicação)
- Análise será **descritiva**, não **inferencial**

**Para POC I**: Aceite que não terá significância estatística. Foque em:
- Análise descritiva (médias, desvios, comparações percentuais)
- Observações qualitativas

**Para POC II**: Com 3 sistemas, poderá aplicar:
- Testes t ou Mann-Whitney U
- Cálculo de effect size (Cohen's d)
- Intervalos de confiança

### 4. Registro de Decisões (Design Decisions)

**Criar**: `logs/design_decisions.md`

Sempre que a IA sugerir alternativas ou você tomar decisões arquiteturais, registre:

```markdown
## Decisão 001 - Representação de Moedas
**Data**: 2025-11-23
**Contexto**: Como representar diferentes tipos de moedas?
**Alternativas**:
1. Enum com valores (escolhida)
2. Classe Coin com peso/tamanho
3. Strings + dicionário de valores

**Escolha**: Enum
**Justificativa**: Simplicidade, type safety, alinhamento com kata original
**Branch**: ai-tdd
```

**Por que**: Isso vira discussão no relatório (design emergente do TDD).

---

## 📈 ANÁLISE DE VIABILIDADE (10 SEMANAS)

### Cronograma Revisado

| Semana | Atividade | Status |
|--------|-----------|--------|
| 1-2 | Revisão Bibliográfica | ✅ FEITO |
| **3** | **Setup experimental** | ⬅️ **VOCÊ ESTÁ AQUI** |
| 4-5 | Implementação AI-TDD (9 features) | 🔜 |
| 6-7 | Implementação Conventional (9 features) | 🔜 |
| 8 | Testes de aceitação + Mutation Testing | 🔜 |
| 9 | Análise de dados + Gráficos | 🔜 |
| 10 | Escrita do relatório final | 🔜 |

### Estimativa de Tempo por Feature

Com base na literatura (Nagappan et al., 2008):
- **AI-TDD**: ~20-30min/feature (com prompts bem estruturados)
- **Conventional**: ~15-20min/feature (code-first é mais rápido inicialmente)

**9 features × 2 abordagens × 25min = ~7.5 horas de codificação pura**

Adicione:
- Coleta de métricas: ~2 horas
- Testes de aceitação: ~2 horas
- Mutation testing: ~3 horas (lento, mas passivo)
- **Total**: ~15 horas de trabalho prático

**Conclusão**: Viável, mas **sem margem para retrabalho**. Siga o protocolo rigorosamente.

---

## 🎓 CONTRIBUIÇÕES CIENTÍFICAS ESPERADAS

### POC I (Contribuição Preliminar)
1. **Protocolo de TDD-assistido-por-IA**: Primeiro guia estruturado em português
2. **Métricas de Fail-to-Pass** aplicadas a LLMs (seguindo Ahmed et al.)
3. **Comparação controlada** AI-TDD vs Conventional em sistema real

### POC II (Contribuição Consolidada)
4. **Validação com múltiplos sistemas** (n=3)
5. **Análise estatística** com significância
6. **Guia prático para indústria**

---

## 🚨 AMEAÇAS À VALIDADE (RECONHEÇA NO RELATÓRIO)

### Validade Interna
- ❗ **Viés do pesquisador**: Você conhece ambas metodologias
  - Mitigação: Protocolo estrito, logs completos
- ❗ **Efeito de ordem**: Segunda implementação pode ser mais rápida
  - Mitigação: Documentar explicitamente, citar como limitação

### Validade Externa
- ❗ **Generalização limitada**: Um único sistema (POC I)
  - Mitigação: POC II expandirá para 3 sistemas
- ❗ **Domínio específico**: Kata de máquina de vendas
  - Mitigação: Escolhido por ser benchmark conhecido (ROY, 2013)

### Validade de Construção
- ❗ **Mutation Score como proxy de qualidade**: Debatido na literatura
  - Mitigação: Usar múltiplas métricas (triangulação)
- ❗ **Tempo medido inclui interação com IA**: Não isola tempo puro de codificação
  - Mitigação: Registrar número de interações separadamente

### Validade de Conclusão
- ❗ **n=1**: Sem poder estatístico (POC I)
  - Mitigação: Ser honesto nos claims (análise exploratória, não confirmatória)

**IMPORTANTE**: Reconhecer limitações demonstra maturidade científica.

---

## ✅ CHECKLIST FINAL ANTES DE INICIAR

- [x] Ambiente Python 3.11+ configurado
- [x] Dependências instaladas (`requirements.txt`)
- [x] Estrutura de diretórios criada
- [x] Protocolo experimental lido e entendido
- [x] Templates de logs preparados
- [ ] **Modelo de IA escolhido e registrado** ⬅️ **FAZER AGORA**
- [ ] **Branch main com README atualizado** ⬅️ **FAZER AGORA**
- [ ] Teste de smoke (rodar `pytest --version`, etc.)

---

## 📝 PRÓXIMOS PASSOS IMEDIATOS

### 1. Escolher e Registrar Modelo de IA
```bash
# FAZER AGORA
echo "MODELO: [GPT-4 / Claude 3.5 / Gemini 2.0]" > logs/ai_model.txt
echo "VERSÃO: [específica]" >> logs/ai_model.txt
echo "DATA: $(date)" >> logs/ai_model.txt
echo "JUSTIFICATIVA: [capacidade de seguir instruções TDD]" >> logs/ai_model.txt
```

### 2. Commit Setup Inicial
```bash
git add .
git commit -m "chore: setup experimental infrastructure for POC1

- Add experimental protocol
- Configure testing tools (pytest, mutmut, radon)
- Create metrics collection scripts
- Setup logging templates
- Document methodology"
git push origin main
```

### 3. Testar Pipeline
```bash
# Criar teste dummy para validar pipeline
mkdir -p src/domain tests/domain
touch src/domain/__init__.py tests/domain/__init__.py

# Criar teste simples
cat > tests/domain/test_smoke.py << 'EOF'
def test_smoke():
    """Smoke test para validar setup"""
    assert True
EOF

# Executar pipeline completo
pytest --cov=src --cov-branch
radon cc src/ -a
```

### 4. Iniciar Feature 1 (Segunda-feira)
- Seguir `guia_pratico_execucao.md` passo-a-passo
- Feature: Accept Coins
- Branch: `feature/ai-tdd/accept-coins`

---

## 💡 DICAS DE OURO

1. **Seja OBSESSIVAMENTE consistente**: Mesmos prompts, mesma estrutura, sempre
2. **Documente TUDO**: Se não está no log, não aconteceu (cientificamente)
3. **Não trapaceie**: Se teste não falhou, não registre como RED
4. **Commits atômicos**: Um commit por feature completa
5. **Backup frequente**: `git push` a cada feature
6. **Não otimize prematuramente**: Siga o protocolo mesmo se parecer lento

---

## 📚 REFERÊNCIAS PARA CITAR NO RELATÓRIO

Certifique-se de citar:

**TDD Clássico**:
- Beck (2003) - Definição canônica
- Nagappan et al. (2008) - Dados industriais (40-90% redução de defeitos)
- Fucci et al. (2017) - Granularidade vs. sequenciamento

**TDD com IA**:
- Ahmed et al. (2024) - Fail-to-Pass metric
- Mathews & Nagappan (2024) - Test-Driven Code Generation
- Piya & Sullivan (2024) - LLM4TDD best practices

**Metodologia**:
- Wohlin et al. (2012) - Experimentação em Engenharia de Software
- Juristo & Moreno (2001) - Basics of Software Engineering Experimentation

---

## 🎯 CRITÉRIO DE SUCESSO DA POC I

**Mínimo Aceitável**:
- ✅ Ambas implementações funcionais (passam testes de aceitação)
- ✅ Dados de todas as métricas coletados
- ✅ Relatório com análise descritiva
- ✅ Ameaças à validade reconhecidas

**Ideal**:
- ✅ Mutation score ≥ 80% em ambas
- ✅ Coverage ≥ 90% em ambas
- ✅ Diferenças percentuais claras entre abordagens
- ✅ Insights qualitativos ricos (dos logs de interação)

---

## 📞 QUANDO BUSCAR ORIENTAÇÃO

Consulte seu orientador (Prof. Marco Túlio) se:
- Encontrar inconsistências nos dados coletados
- Mutation testing revelar problemas graves em ambas abordagens
- Precisar ajustar o escopo (reduzir features)
- Tiver dúvidas sobre análise estatística

---

## ✨ CONCLUSÃO

Você tem:
- ✅ Base teórica sólida
- ✅ Protocolo bem estruturado
- ✅ Ferramental adequado
- ✅ Tempo viável (apertado, mas viável)

**Recomendação**: EXECUTE o protocolo exatamente como está. O rigor científico virá da consistência, não da perfeição.

**Próximo milestone**: Ao final da Semana 5, você deve ter 9 features implementadas em AI-TDD com logs completos.

---

**Boa sorte! Você está pronto para começar. 🚀**

---

_Documento preparado em: 23 de Novembro de 2025_  
_Revisado por: GitHub Copilot (Assistente de IA)_
