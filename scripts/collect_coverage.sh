#!/bin/bash
# Script para coletar cobertura de código de uma feature

set -e

BRANCH=$1
FEATURE=$2

if [ -z "$BRANCH" ] || [ -z "$FEATURE" ]; then
    echo "Uso: ./collect_coverage.sh <branch> <feature>"
    echo "Exemplo: ./collect_coverage.sh ai-tdd accept-coins"
    exit 1
fi

echo "📊 Coletando cobertura para: $BRANCH/$FEATURE"

# Executar testes com cobertura
pytest --cov=src \
       --cov-branch \
       --cov-report=json \
       --cov-report=term-missing \
       --cov-report=html

# Renomear arquivos de saída
mv coverage.json metrics/coverage_${BRANCH}_${FEATURE}.json
mv htmlcov metrics/htmlcov_${BRANCH}_${FEATURE}

echo "✅ Cobertura salva em: metrics/coverage_${BRANCH}_${FEATURE}.json"
echo "📂 Relatório HTML em: metrics/htmlcov_${BRANCH}_${FEATURE}/index.html"
