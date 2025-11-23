# Spec-Driven Document AI Copilot

Um sistema inteligente de desenvolvimento orientado por especificações que utiliza diferentes personas do GitHub Copilot para automatizar fluxos de trabalho de desenvolvimento de software.

## ℹ️ Referências Spec-Driven

A parte de desenvolvimento orientado por especificações (personas Steering, Planner e Executor) foi adaptada do projeto original [spec-driven-ai-coding](https://github.com/andreskull/spec-driven-ai-coding/) para uso integrado com o GitHub Copilot.  
Agora, todo o fluxo de especificação, planejamento e execução pode ser automatizado via comandos das personas, facilitando o desenvolvimento assistido por IA.

## 🚀 Recomendação de Uso

**RECOMENDADO**: Use o **Claude Sonnet em modo agente** para melhor execução do fluxo completo. O modo agente permite que o Claude execute sequencialmente todas as personas necessárias, mantendo contexto entre as etapas e garantindo maior consistência no processo.

## 📋 Estrutura do Projeto

```
spec-driven-document-ai-copilot/
├── copilot-instructions.md          # Instruções principais do sistema
├── README.md                       # Este arquivo
└── copilot-personas/               # Personas especializadas
    ├── document-ai.md              # Documentador técnico
    ├── executor.md                 # Executor de implementações
    ├── planner.md                  # Planejador de features
    ├── reviewer.md                 # Revisor de qualidade
    └── steering.md                 # Arquiteto de direcionamento
```

## 🎯 Sistema de Personas

O sistema utiliza 5 personas especializadas, cada uma ativada por comandos específicos:

### 📐 Steering Architect
**Comandos**: `"Create the steering files"`, `"setup project structure"`, `"analyze codebase structure"`
- Analisa estrutura do projeto
- Cria arquivos de direcionamento
- Define arquitetura base

### 📋 Planner
**Comandos**: `"Plan feature"`, `"create specification"`, `"design new feature"`
- Cria especificações técnicas detalhadas
- Analisa requisitos
- Define roadmap de implementação

### ⚡ Executor
**Comandos**: `"Implement task"`, `"execute"`, `"build feature"`
- Implementa código baseado em specs
- Segue padrões estabelecidos
- Executa desenvolvimento

### 🔍 Reviewer
**Comandos**: `"review code"`, `"quality check"`, `"validate implementation"`
- Revisão completa de código
- Validação de segurança
- Criação de roteiros de teste

### 📚 Document AI
**Comandos**: `"documentação"`, `"documentar"`, `"generate docs"`
- Documentação técnica completa
- Regras de negócio simplificadas
- Análise de débitos técnicos

## 🔄 Fluxo de Desenvolvimento Recomendado

### 1. **Inicialização do Projeto**
```
"Create the steering files"
```
- Executa Steering Architect
- Analisa estrutura existente
- Cria direcionamento técnico

### 2. **Planejamento de Features**
```
"Plan feature [nome-da-feature]"
```
- Executa Planner
- Cria especificação técnica
- Define tarefas de implementação

### 3. **Implementação**
```
"Implement task [task-id]"
```
- Executa Executor
- Implementa baseado na spec
- Segue padrões estabelecidos

### 4. **Revisão e Qualidade**
```
"review code"
```
- Executa Reviewer
- Valida implementação
- Cria roteiro de testes

### 5. **Documentação**
```
"documentar [componente]"
```
- Executa Document AI
- Gera 3 tipos de documentação
- Atualiza knowledge base

## 📚 Casos de Uso

### 🏗️ Caso 1: Projetos Legados

**Objetivo**: Modernizar e documentar sistema existente

**Fluxo**:
1. **Análise Inicial**
   ```
   "analyze codebase structure"
   ```
   - Steering Architect mapeia arquitetura atual
   - Identifica padrões e anti-padrões
   - Cria baseline de documentação

2. **Documentação Existente**
   ```
   "documentar sistema-legado"
   ```
   - Document AI analisa todo o código
   - Gera DevDocs para entendimento técnico
   - Cria BusinessRulesDocs para stakeholders
   - Identifica TechnicalDebtsDocs

3. **Planejamento de Modernização**
   ```
   "Plan feature modernization-roadmap"
   ```
   - Planner cria roadmap de refatoração
   - Define prioridades baseadas em débitos técnicos
   - Especifica etapas de migração

4. **Execução Incremental**
   ```
   "Implement task refactor-module-X"
   ```
   - Executor implementa melhorias por módulo
   - Mantém compatibilidade com sistema existente

### ⚡ Caso 2: Execução de Tarefas

**Objetivo**: Implementar nova funcionalidade do zero

**Fluxo**:
1. **Especificação**
   ```
   "Plan feature user-authentication"
   ```
   - Planner analisa requisitos
   - Cria especificação técnica completa
   - Define interfaces e contratos

2. **Implementação Base**
   ```
   "Implement task auth-001-setup"
   ```
   - Executor cria estrutura base
   - Implementa interfaces definidas
   - Segue padrões do projeto

3. **Implementação de Regras**
   ```
   "Implement task auth-002-business-rules"
   ```
   - Executor implementa lógica de negócio
   - Adiciona validações necessárias

4. **Validação**
   ```
   "review code authentication module"
   ```
   - Reviewer valida implementação
   - Verifica segurança
   - Cria testes de aceitação

### 📖 Caso 3: Documentação de Código

**Objetivo**: Documentar módulos específicos ou sistema completo

**Fluxo**:
1. **Documentação Técnica**
   ```
   "documentar UserController"
   ```
   - Document AI analisa controller específico
   - Gera DevDocs com fluxo completo
   - Mapeia dependências e integrações

2. **Regras de Negócio**
   ```
   "documentar business-rules UserManagement"
   ```
   - Document AI extrai regras de negócio
   - Cria BusinessRulesDocs em linguagem acessível
   - Documenta casos de uso

3. **Análise de Débitos**
   ```
   "documentar technical-debts payment-module"
   ```
   - Document AI identifica melhorias
   - Cria TechnicalDebtsDocs com priorização
   - Sugere refatorações

### 🐛 Caso 4: Correção de Bugs

**Objetivo**: Identificar, corrigir e documentar correções de bugs

**Fluxo**:
1. **Análise do Problema**
   ```
   "analyze codebase structure affected-module"
   ```
   - Steering Architect mapeia área afetada
   - Identifica componentes relacionados
   - Cria contexto para investigação

2. **Planejamento da Correção**
   ```
   "Plan feature bug-fix-login-issue"
   ```
   - Planner analisa o bug reportado
   - Cria especificação da correção
   - Define testes para validação

3. **Implementação da Correção**
   ```
   "Implement task fix-login-validation"
   ```
   - Executor implementa a correção
   - Segue especificação criada
   - Mantém compatibilidade

4. **Validação e Testes**
   ```
   "review code login-fix"
   ```
   - Reviewer valida a correção
   - Cria roteiro de testes de regressão
   - Verifica impactos colaterais

5. **Documentação da Correção**
   ```
   "documentar bug-fix login-validation"
   ```
   - Document AI documenta a correção
   - Atualiza conhecimento sobre o módulo
   - Registra lições aprendidas

## 🛠️ Configuração

1. **Crie a estrutura na raiz do projeto**: Crie a pasta `.github/` na **raiz do seu projeto**
2. **Copie os arquivos da pasta** `spec-driven-document-ai-copilot` para a pasta `.github/` do seu projeto
3. **Confira a estrutura**  na seção📋 Estrutura de Arquivos Gerados

4. **Adapte as instruções** em `copilot-instructions.md` para sua tecnologia
5. **Execute o fluxo** começando com `"Create the steering files"`

> ⚠️ **IMPORTANTE**: A pasta `.github/` deve estar na **raiz do seu projeto** para que o GitHub Copilot reconheça automaticamente as configurações das personas.

## 💡 Dicas de Uso

- **Use comandos exatos**: As palavras-chave devem corresponder exatamente aos triggers
- **Uma persona por vez**: Não misture comandos de personas diferentes
- **Siga a sequência**: Respeite o fluxo recomendado para melhores resultados
- **Mode agente**: Prefira Claude Sonnet em modo agente para execução completa
- **Contexto**: Mantenha o contexto entre execuções para consistência

## 📋 Estrutura de Arquivos Gerados
#### A estrutura abaixo engloba os arquivos base e as pastas geradas pós execução do spec driven com document-ai.

```
projeto/
├── .ai-rules/
│   ├── product.md
│   ├── structure.md
│   └── tech.md
├── .github/
│   ├── steering/                    # Arquivos de direcionamento
│   └── copilot-personas/           # Personas do sistema
├── specs/                          # Especificações técnicas
│   └── {feature_name}/
└── DocumentAIReadme/               # Documentação gerada
    ├── DevDocs/                    # Documentação técnica
    ├── BusinessRulesDocs/          # Regras de negócio
    └── TechnicalDebtsDocs/         # Débitos técnicos
```

## 🤝 Contribuição

Para contribuir com o sistema:
1. Entenda o fluxo das personas
2. Teste mudanças em projeto piloto
3. Documente alterações
4. Submeta melhorias via PR
