# 📦 Índice de Arquivos Criados - Setup POC1

## ✅ O QUE FOI CRIADO PARA VOCÊ

---

## 📁 Estrutura de Diretórios

```
POC_1/
├── .ai-rules/              ✅ CRIADO
├── .github/                ✅ EXISTENTE (atualizado)
├── logs/                   ✅ CRIADO
├── metrics/                ✅ CRIADO
├── poc_specs/              ✅ EXISTENTE (expandido)
├── scripts/                ✅ CRIADO
├── src/                    ⏳ CRIAR AO IMPLEMENTAR
└── tests/                  ⏳ CRIAR AO IMPLEMENTAR
```

---

## 📄 Arquivos de Configuração

### `.github/copilot-personas/` - Agentes de IA Especializados
| Arquivo | Descrição | Comando de Ativação | Status |
|---------|-----------|---------------------|--------|
| `ai-tdd-test-agent.md` | Gera testes (RED phase) | "Write test for..." | ✅ |
| `ai-tdd-implementation-agent.md` | Implementa código mínimo (GREEN) | "Implement minimal code..." | ✅ |
| `ai-tdd-refactor-agent.md` | Refatora mantendo testes verdes | "Refactor..." | ✅ |
| `conventional-agent.md` | Code-first + tests after | "Implement feature..." | ✅ |
| `planner.md` | Cria specs (requirements/design/tasks) | "Plan feature..." | ✅ |

**IMPORTANTE**: Estes agentes já estão configurados. Use-os ao invés de `.ai-rules/` (deletado por ser redundante)

### Configurações do Projeto
| Arquivo | Descrição | Status |
|---------|-----------|--------|
| `pytest.ini` | Configuração do pytest (cobertura, markers) | ✅ |
| `pyproject.toml` | Config black, isort, pylint, coverage | ✅ |
| `.gitignore` | Arquivos a ignorar no git | ✅ |
| `requirements.txt` | Dependências Python (pytest, mutmut, etc.) | ✅ |

---

## 📊 Protocolo e Documentação

### `poc_specs/` - Documentação do Experimento
| Arquivo | Descrição | Páginas | Status |
|---------|-----------|---------|--------|
| `PropostaPOC.md` | Proposta original do TCC | 4 | ✅ Existente |
| `revisao_bibliografica.md` | Revisão da literatura | 8 | ✅ Existente |
| `vending_machine_kata.md` | Especificação da Kata | 3 | ✅ Existente |
| `protocolo_experimental.md` | **Protocolo científico completo** | 12 | ✅ **NOVO** |
| `guia_pratico_execucao.md` | **Passo-a-passo de execução** | 10 | ✅ **NOVO** |
| `guia_metricas_detalhado.md` | **Explicação de TODAS as métricas** | 15 | ✅ **NOVO** |
| `sumario_executivo_metodologia.md` | **Análise crítica + recomendações** | 8 | ✅ **NOVO** |

---

## 🔧 Scripts de Automação

### `scripts/` - Ferramentas de Coleta e Análise
| Arquivo | Tipo | Função | Status |
|---------|------|--------|--------|
| `analyze_metrics.py` | Python | Consolida e compara métricas | ✅ |
| `collect_coverage.sh` | Bash | Coleta cobertura de uma feature | ✅ |
| `run_mutation_tests.sh` | Bash | Executa mutation testing | ✅ |
| `log_tdd_cycle.sh` | Bash | **Helper interativo para registrar M1-M3** | ✅ **NOVO** |

**Permissões**: Scripts `.sh` já estão executáveis (`chmod +x`)

---

## 📈 Templates de Métricas

### `metrics/` - Dados Experimentais
| Arquivo | Descrição | Status |
|---------|-----------|--------|
| `fail_to_pass_tracking.csv` | Registro de ciclos Red-Green-Refactor | ✅ Template |
| `defects.csv` | Registro de defeitos encontrados | ✅ Template |
| `.gitkeep` | Mantém diretório no git | ✅ |

**Nota**: Arquivos `.json`, `.xml` serão gerados durante a execução

---

## 📝 Templates de Logging

### `logs/` - Interações com IA
| Arquivo | Descrição | Status |
|---------|-----------|--------|
| `.gitkeep` | Mantém diretório no git | ✅ |
| `TEMPLATE_interactions.md` | 📋 **Criar manualmente** (ver guia) | ⏳ |

**Arquivos a serem criados durante execução**:
- `interactions_ai-tdd_{feature}.md`
- `interactions_conventional_{feature}.md`
- `time_ai-tdd.log`
- `time_conventional.log`
- `ai_model.txt` (registrar modelo escolhido)

---

## 📚 Documentação do Usuário

### Raiz do Projeto
| Arquivo | Descrição | Status |
|---------|-----------|--------|
| `README.md` | Overview do projeto, quick start | ✅ |

---

## ⏳ Arquivos a CRIAR Durante Execução

### Quando implementar features:

```
src/
├── __init__.py                          ⏳ Criar ao iniciar
├── domain/
│   ├── __init__.py                      ⏳ Criar ao iniciar
│   ├── vending_machine.py               ⏳ Feature por feature
│   ├── coin.py                          ⏳ Conforme necessário
│   ├── product.py                       ⏳ Conforme necessário
│   └── exceptions.py                    ⏳ Se necessário
└── interface/
    ├── __init__.py                      ⏳ Criar ao fazer CLI
    └── cli.py                           ⏳ Última feature

tests/
├── __init__.py                          ⏳ Criar ao iniciar
├── conftest.py                          ⏳ Se precisar fixtures
├── domain/
│   ├── __init__.py                      ⏳ Criar ao iniciar
│   ├── test_vending_machine.py          ⏳ Feature por feature
│   ├── test_coin.py                     ⏳ Se necessário
│   └── test_product.py                  ⏳ Se necessário
└── interface/
    ├── __init__.py                      ⏳ Criar ao fazer CLI
    └── test_cli.py                      ⏳ Última feature

specs/
├── accept-coins/
│   ├── requirements.md                  ⏳ Gerado por Planner
│   ├── design.md                        ⏳ Gerado por Planner
│   └── tasks.md                         ⏳ Gerado por Planner
├── select-product/
│   └── ...                              ⏳ Para cada feature
└── ...                                  ⏳ 9 features no total
```

---

## 🎯 Checklist de Uso

### AGORA (Antes de Começar)
- [ ] Ler `sumario_executivo_metodologia.md` **COMPLETO**
- [ ] Ler `protocolo_experimental.md` **COMPLETO**
- [ ] Ler `guia_pratico_execucao.md` (ao menos Seção 1)
- [ ] Instalar dependências: `pip install -r requirements.txt`
- [ ] Escolher e registrar modelo de IA em `logs/ai_model.txt`
- [ ] Fazer commit inicial do setup

### DURANTE A EXECUÇÃO
- [ ] Seguir `guia_pratico_execucao.md` passo-a-passo
- [ ] Consultar `.ai-rules/*.md` para prompts à IA
- [ ] Registrar TODAS interações em `logs/`
- [ ] Coletar métricas após cada feature

### APÓS IMPLEMENTAÇÃO
- [ ] Executar `python scripts/analyze_metrics.py --compare`
- [ ] Gerar visualizações (gráficos)
- [ ] Executar testes de aceitação manual
- [ ] Escrever relatório final

---

## 📖 Ordem de Leitura Recomendada

1. **PRIMEIRO**: `sumario_executivo_metodologia.md` (15-20min)
   - Entenda o contexto, pontos fortes e fracos da metodologia
   
2. **SEGUNDO**: `guia_metricas_detalhado.md` (30-40min) ⭐ **NOVO**
   - Entenda TODAS as 11 métricas e quando coletar cada uma
   
3. **TERCEIRO**: `protocolo_experimental.md` (30-40min)
   - Estude as métricas e instrumentação técnica
   
4. **QUARTO**: `guia_pratico_execucao.md` (20-30min)
   - Veja o passo-a-passo prático com comandos exatos
   
5. **CONSULTA**: `.github/copilot-personas/*.md` (durante execução)
   - Use os agentes especializados com comandos corretos

6. **REFERÊNCIA**: `revisao_bibliografica.md` (ao escrever relatório)
   - Cite autores e evidências

**Total de leitura**: ~2 horas

---

## 💾 Como Instalar

```bash
# 1. Ativar ambiente virtual
cd ~/Documents/UFMG/2025_2/POC1/POC_1
python3.11 -m venv venv
source venv/bin/activate

# 2. Atualizar pip
pip install --upgrade pip

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Verificar instalação
pytest --version        # Deve mostrar 8.x
mutmut --version       # Deve mostrar 2.4.x
radon --version        # Deve mostrar 6.x
black --version        # Deve mostrar 23.x

# 5. Criar estrutura básica
mkdir -p src/domain src/interface tests/domain tests/interface specs

# 6. Criar __init__.py vazios
touch src/__init__.py src/domain/__init__.py src/interface/__init__.py
touch tests/__init__.py tests/domain/__init__.py tests/interface/__init__.py

# 7. Teste de smoke
cat > tests/test_smoke.py << 'EOF'
def test_setup():
    """Verifica que setup está funcionando"""
    assert True
EOF

pytest tests/test_smoke.py -v

# Se passou, você está pronto! ✅
```

---

## 🚀 Como Começar a Implementar

```bash
# 1. Registrar modelo de IA
echo "MODELO: GPT-4 Turbo" > logs/ai_model.txt
echo "VERSÃO: gpt-4-turbo-2024-04-09" >> logs/ai_model.txt
echo "DATA: $(date)" >> logs/ai_model.txt

# 2. Commit setup
git add .
git commit -m "chore: setup POC1 experimental infrastructure"
git push origin main

# 3. Criar branch para primeira feature (AI-TDD)
git checkout -b feature/ai-tdd/accept-coins

# 4. Iniciar log de tempo
echo "START: $(date -Iseconds)" >> logs/time_ai-tdd.log

# 5. Abrir GitHub Copilot Chat e iniciar:
# "Plan feature: Accept Coins based on @vending_machine_kata.md"

# 6. Seguir guia_pratico_execucao.md a partir da Seção "GRUPO A"
```

---

## ❓ FAQ

**Q: Devo modificar algum arquivo criado?**  
A: Não modifique `.ai-rules/`, `pytest.ini`, `pyproject.toml` a menos que tenha um motivo forte. Eles estão otimizados para o experimento.

**Q: E se eu encontrar um bug em um script?**  
A: Corrija, mas documente a correção em `logs/design_decisions.md` (criar arquivo).

**Q: Posso adicionar métricas extras?**  
A: Sim, mas não remova as métricas já definidas (para manter alinhamento com literatura).

**Q: Quanto tempo isso vai levar?**  
A: Implementação: ~15h. Análise: ~5h. Relatório: ~10h. **Total: ~30h** (3 semanas em part-time).

---

## ✅ Status Final

| Categoria | Status |
|-----------|--------|
| Documentação Teórica | ✅ 100% |
| Protocolo Experimental | ✅ 100% |
| Configuração de Ferramentas | ✅ 100% |
| Scripts de Automação | ✅ 100% |
| Templates de Coleta | ✅ 100% |
| Guias de Uso | ✅ 100% |
| Implementação do Sistema | ⏳ 0% (iniciar agora) |

---

**Você está 100% pronto para começar a implementação! 🎉**

**Próximo passo**: Ler `sumario_executivo_metodologia.md` agora.

---

_Índice gerado em: 23 de Novembro de 2025_
