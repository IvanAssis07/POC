"""
Script para consolidar e analisar métricas coletadas durante o experimento.

Este script processa:
- Cobertura de código (coverage.json)
- Complexidade ciclomática (radon)
- Mutation score (mutmut)
- Tempo de desenvolvimento
- Número de interações com IA

Uso:
    python scripts/analyze_metrics.py --branch ai-tdd
    python scripts/analyze_metrics.py --branch conventional
    python scripts/analyze_metrics.py --compare  # Compara ambas
"""

import argparse
import json
from pathlib import Path
from typing import Dict, Any, List
import pandas as pd
from datetime import datetime


def parse_coverage_files(branch: str) -> Dict[str, float]:
    """Processa arquivos de cobertura de uma branch.
    
    Args:
        branch: Nome da branch (ai-tdd ou conventional)
        
    Returns:
        Dict com métricas agregadas de cobertura
    """
    metrics_dir = Path("metrics")
    coverage_files = list(metrics_dir.glob(f"coverage_{branch}_*.json"))
    
    total_line_coverage = []
    total_branch_coverage = []
    
    for file in coverage_files:
        with open(file, 'r') as f:
            data = json.load(f)
            # pytest-cov format
            if 'totals' in data:
                total_line_coverage.append(data['totals']['percent_covered'])
                # Branch coverage está em 'percent_covered_display' com --cov-branch
    
    return {
        "avg_line_coverage": sum(total_line_coverage) / len(total_line_coverage) if total_line_coverage else 0,
        "min_line_coverage": min(total_line_coverage) if total_line_coverage else 0,
        "max_line_coverage": max(total_line_coverage) if total_line_coverage else 0,
    }


def parse_complexity_files(branch: str) -> Dict[str, float]:
    """Processa arquivos de complexidade ciclomática.
    
    Args:
        branch: Nome da branch
        
    Returns:
        Dict com métricas de complexidade
    """
    metrics_dir = Path("metrics")
    complexity_files = list(metrics_dir.glob(f"complexity_{branch}_*.json"))
    
    all_complexities = []
    
    for file in complexity_files:
        with open(file, 'r') as f:
            data = json.load(f)
            # radon cc -j format: list of dicts with 'complexity' key
            for item in data:
                if isinstance(item, dict) and 'complexity' in item:
                    all_complexities.append(item['complexity'])
    
    return {
        "avg_complexity": sum(all_complexities) / len(all_complexities) if all_complexities else 0,
        "max_complexity": max(all_complexities) if all_complexities else 0,
        "functions_above_10": sum(1 for c in all_complexities if c > 10),
    }


def parse_time_log(branch: str) -> float:
    """Calcula tempo total de desenvolvimento.
    
    Args:
        branch: Nome da branch
        
    Returns:
        Tempo em minutos
    """
    log_file = Path(f"logs/time_{branch}.log")
    
    if not log_file.exists():
        return 0.0
    
    with open(log_file, 'r') as f:
        lines = f.readlines()
    
    start_times = []
    end_times = []
    
    for line in lines:
        if line.startswith("START:"):
            timestamp = line.split("START:")[1].strip()
            start_times.append(datetime.fromisoformat(timestamp))
        elif line.startswith("END:"):
            timestamp = line.split("END:")[1].strip()
            end_times.append(datetime.fromisoformat(timestamp))
    
    total_minutes = 0.0
    for start, end in zip(start_times, end_times):
        delta = end - start
        total_minutes += delta.total_seconds() / 60
    
    return total_minutes


def count_interactions(branch: str) -> int:
    """Conta número de interações com IA.
    
    Args:
        branch: Nome da branch
        
    Returns:
        Total de prompts
    """
    logs_dir = Path("logs")
    interaction_files = list(logs_dir.glob(f"interactions_{branch}_*.md"))
    
    total_interactions = 0
    
    for file in interaction_files:
        with open(file, 'r') as f:
            content = f.read()
            # Conta ocorrências de "### Interação"
            total_interactions += content.count("### Interação")
    
    return total_interactions


def parse_mutation_score(branch: str) -> float:
    """Calcula mutation score médio.
    
    Args:
        branch: Nome da branch
        
    Returns:
        Mutation score (0-100)
    """
    metrics_dir = Path("metrics")
    mutmut_files = list(metrics_dir.glob(f"mutmut_{branch}_*.xml"))
    
    # Simplificação: assumir que você vai extrair manualmente do output do mutmut
    # ou parsear o XML do JUnit
    # Por enquanto, retornar placeholder
    return 0.0  # TODO: Implementar parsing do XML


def calculate_loc_ratio(branch: str) -> float:
    """Calcula razão LOC_tests / LOC_production.
    
    Args:
        branch: Nome da branch
        
    Returns:
        Razão de linhas de código
    """
    # Usar cloc ou pygount
    # Simplificação: assumir que você executa manualmente
    return 0.0  # TODO: Implementar contagem de LOC


def calculate_metrics(branch: str) -> Dict[str, Any]:
    """Consolida todas as métricas de uma branch.
    
    Args:
        branch: Nome da branch (ai-tdd ou conventional)
        
    Returns:
        Dict com todas as métricas
    """
    print(f"📊 Calculando métricas para branch: {branch}")
    
    coverage = parse_coverage_files(branch)
    complexity = parse_complexity_files(branch)
    time_minutes = parse_time_log(branch)
    interactions = count_interactions(branch)
    mutation_score = parse_mutation_score(branch)
    loc_ratio = calculate_loc_ratio(branch)
    
    return {
        "branch": branch,
        "avg_line_coverage": coverage["avg_line_coverage"],
        "min_line_coverage": coverage["min_line_coverage"],
        "max_line_coverage": coverage["max_line_coverage"],
        "avg_complexity": complexity["avg_complexity"],
        "max_complexity": complexity["max_complexity"],
        "functions_above_10": complexity["functions_above_10"],
        "total_time_minutes": time_minutes,
        "total_interactions": interactions,
        "mutation_score": mutation_score,
        "loc_ratio": loc_ratio,
    }


def compare_branches():
    """Compara métricas entre AI-TDD e Conventional."""
    print("🔍 Comparando branches AI-TDD vs Conventional\n")
    
    ai_tdd_metrics = calculate_metrics("ai-tdd")
    conventional_metrics = calculate_metrics("conventional")
    
    df = pd.DataFrame([ai_tdd_metrics, conventional_metrics])
    
    print("\n📈 COMPARAÇÃO DE MÉTRICAS")
    print("=" * 80)
    print(df.to_string(index=False))
    print("=" * 80)
    
    # Salvar CSV
    output_file = Path("metrics/final_comparison.csv")
    df.to_csv(output_file, index=False)
    print(f"\n✅ Relatório salvo em: {output_file}")
    
    # Análise de diferenças percentuais
    print("\n📊 DIFERENÇAS PERCENTUAIS (AI-TDD vs Conventional)")
    print("=" * 80)
    
    for col in df.columns:
        if col == "branch":
            continue
        
        ai_value = ai_tdd_metrics[col]
        conv_value = conventional_metrics[col]
        
        if conv_value == 0:
            continue
        
        diff_pct = ((ai_value - conv_value) / conv_value) * 100
        symbol = "📈" if diff_pct > 0 else "📉" if diff_pct < 0 else "➡️"
        
        print(f"{symbol} {col}: {diff_pct:+.2f}%")
    
    print("=" * 80)


def main():
    parser = argparse.ArgumentParser(description="Analisar métricas do experimento TDD")
    parser.add_argument(
        "--branch",
        choices=["ai-tdd", "conventional"],
        help="Branch para analisar individualmente"
    )
    parser.add_argument(
        "--compare",
        action="store_true",
        help="Comparar ambas as branches"
    )
    
    args = parser.parse_args()
    
    if args.compare:
        compare_branches()
    elif args.branch:
        metrics = calculate_metrics(args.branch)
        print(json.dumps(metrics, indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
