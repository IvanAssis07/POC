#!/bin/bash
# Script para executar mutation testing

set -e

BRANCH=$1
FEATURE=$2

if [ -z "$BRANCH" ] || [ -z "$FEATURE" ]; then
    echo "Uso: ./run_mutation_tests.sh <branch> <feature>"
    echo "Exemplo: ./run_mutation_tests.sh ai-tdd accept-coins"
    exit 1
fi

echo "🧬 Executando mutation testing para: $BRANCH/$FEATURE"
echo "⚠️  Isso pode levar vários minutos..."

# Limpar cache anterior
rm -rf .mutmut-cache

# Executar mutmut
mutmut run --paths-to-mutate=src/

# Gerar relatório
mutmut results

# Exportar para JUnit XML
mutmut junitxml > metrics/mutmut_${BRANCH}_${FEATURE}.xml

# Mostrar resumo
echo ""
echo "📊 Resumo do Mutation Testing:"
mutmut results

echo ""
echo "✅ Resultados salvos em: metrics/mutmut_${BRANCH}_${FEATURE}.xml"
