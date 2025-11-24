#!/bin/bash
# Script helper para registrar ciclos TDD

FEATURE=$1
TEST_CASE=$2
BRANCH=$3

if [ -z "$FEATURE" ] || [ -z "$TEST_CASE" ] || [ -z "$BRANCH" ]; then
    echo "Uso: ./log_tdd_cycle.sh <feature> <test_case> <branch>"
    echo "Exemplo: ./log_tdd_cycle.sh accept-coins test_accept_nickel ai-tdd"
    exit 1
fi

echo ""
echo "🔴 RED Phase - Execute o teste e veja se FALHA"
echo "pytest tests/domain/test_*.py::$TEST_CASE -v"
echo ""
read -p "O teste COMPILOU corretamente na primeira tentativa? (y/n): " compiled
read -p "O teste FALHOU como esperado? (y/n): " failed

if [ "$compiled" = "y" ]; then
    TEST_CORRECT="YES"
else
    TEST_CORRECT="NO"
fi

if [ "$failed" = "y" ]; then
    RED_STATUS="FAIL"
else
    RED_STATUS="PASS"
fi

echo ""
echo "🟢 GREEN Phase - Implemente o código mínimo"
echo ""
read -p "Pressione ENTER após implementar o código..."
echo "Execute: pytest tests/domain/test_*.py::$TEST_CASE -v"
echo ""
read -p "O teste PASSOU agora? (y/n): " passed

if [ "$passed" = "y" ]; then
    GREEN_STATUS="PASS"
else
    GREEN_STATUS="FAIL"
fi

echo ""
echo "♻️  REFACTOR Phase (opcional)"
read -p "Você refatorou o código? (y/n): " refactored

if [ "$refactored" = "y" ]; then
    REFACTOR_DONE="YES"
else
    REFACTOR_DONE="NO"
fi

# Registrar no CSV
TIMESTAMP=$(date -Iseconds)
echo "$FEATURE,$TEST_CASE,$TEST_CORRECT,$RED_STATUS,$GREEN_STATUS,$REFACTOR_DONE,$TIMESTAMP,$BRANCH" >> metrics/fail_to_pass_tracking.csv

echo ""
echo "✅ Ciclo registrado em metrics/fail_to_pass_tracking.csv"
echo ""
tail -n 1 metrics/fail_to_pass_tracking.csv
