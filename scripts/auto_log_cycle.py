#!/usr/bin/env python3
"""
Auto-Logger para Ciclos TDD

Este script monitora a execução de testes e automaticamente:
- Conta interações (M9)
- Registra timestamps (M8)
- Coleta coverage incremental (M4/M5)
- Calcula complexidade por arquivo (M6)

Uso:
    python scripts/auto_log_cycle.py start accept-coins ai-tdd
    # ... trabalho ...
    python scripts/auto_log_cycle.py test accept-coins test_accept_nickel ai-tdd
    python scripts/auto_log_cycle.py implement accept-coins test_accept_nickel ai-tdd
    python scripts/auto_log_cycle.py end accept-coins ai-tdd
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional


class TDDCycleLogger:
    """Automatiza coleta de métricas durante ciclos TDD"""
    
    def __init__(self, feature: str, branch: str):
        self.feature = feature
        self.branch = branch
        self.base_dir = Path(__file__).parent.parent
        self.metrics_dir = self.base_dir / "metrics"
        self.logs_dir = self.base_dir / "logs"
        
        # Arquivos de estado
        self.state_file = self.metrics_dir / f"state_{branch}_{feature}.json"
        self.interaction_log = self.logs_dir / f"interactions_{branch}_{feature}.md"
        self.time_log = self.logs_dir / f"time_{branch}.log"
        self.tracking_csv = self.metrics_dir / "fail_to_pass_tracking.csv"
        
    def start_feature(self):
        """Inicia timer para uma feature"""
        timestamp = datetime.now().isoformat()
        
        # Criar arquivo de estado
        state = {
            "feature": self.feature,
            "branch": self.branch,
            "start_time": timestamp,
            "interaction_count": 0,
            "tests": {}
        }
        
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)
        
        # Registrar no log de tempo
        with open(self.time_log, 'a') as f:
            f.write(f"START: {timestamp} # {self.feature}\n")
        
        # Criar template de log de interações
        if not self.interaction_log.exists():
            with open(self.interaction_log, 'w') as f:
                f.write(f"# Feature: {self.feature}\n")
                f.write(f"## Branch: {self.branch}\n")
                f.write(f"## Data: {datetime.now().strftime('%Y-%m-%d')}\n\n")
        
        print(f"✅ Feature '{self.feature}' iniciada em {self.branch}")
        print(f"📝 Log de interações: {self.interaction_log}")
        
    def log_interaction(self, interaction_type: str, prompt: str, response: Optional[str] = None):
        """Registra uma interação com a IA"""
        state = self._load_state()
        state["interaction_count"] += 1
        count = state["interaction_count"]
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Adicionar ao log markdown
        with open(self.interaction_log, 'a') as f:
            f.write(f"### Interação {count} - [{timestamp}] - {interaction_type}\n")
            f.write(f"**Prompt**:\n```\n{prompt}\n```\n\n")
            if response:
                f.write(f"**Resposta**:\n```\n{response}\n```\n\n")
            f.write("---\n\n")
        
        self._save_state(state)
        print(f"📝 Interação #{count} registrada ({interaction_type})")
        
    def log_test_phase(self, test_name: str, phase: str):
        """
        Registra fase de um teste (RED/GREEN/REFACTOR)
        
        Args:
            test_name: Nome do teste (ex: test_accept_nickel)
            phase: RED, GREEN, ou REFACTOR
        """
        state = self._load_state()
        
        if test_name not in state["tests"]:
            state["tests"][test_name] = {
                "created_at": datetime.now().isoformat(),
                "test_correct_first_try": None,
                "red_status": None,
                "green_status": None,
                "refactor_done": "NO"
            }
        
        test_data = state["tests"][test_name]
        
        if phase == "RED":
            # Executar teste e verificar se falha
            result = self._run_pytest(test_name)
            test_data["red_status"] = "FAIL" if result["failed"] else "PASS"
            
            # Verificar se teste compilou corretamente
            if result["compile_error"]:
                test_data["test_correct_first_try"] = "NO"
                print(f"❌ Teste tem erro de compilação/sintaxe")
            else:
                test_data["test_correct_first_try"] = "YES"
                print(f"✅ Teste compilou corretamente")
            
            if test_data["red_status"] == "FAIL":
                print(f"🔴 RED: Teste falhou como esperado")
            else:
                print(f"⚠️  WARNING: Teste passou imediatamente (não seguiu TDD!)")
                
        elif phase == "GREEN":
            result = self._run_pytest(test_name)
            test_data["green_status"] = "PASS" if result["passed"] else "FAIL"
            
            if test_data["green_status"] == "PASS":
                print(f"🟢 GREEN: Teste passou após implementação")
                print(f"\n{'='*60}")
                print(f"🎯 PRÓXIMO PASSO OBRIGATÓRIO: REFACTOR")
                print(f"{'='*60}")
                print(f"Execute: python scripts/auto_log_cycle.py refactor {self.feature} {test_name} {self.branch}")
                print(f"\nO Refactor Agent irá:")
                print(f"  1. Analisar código para code smells e violações SOLID")
                print(f"  2. Se encontrar problemas: sugerir refatoração")
                print(f"  3. Se código estiver limpo: confirmar 'No refactoring needed'")
                print(f"\n⚠️  IMPORTANTE: Sempre execute esta fase, mesmo que não haja mudanças!")
                print(f"{'='*60}\n")
            else:
                print(f"❌ Teste ainda está falhando")
                
        elif phase == "REFACTOR":
            test_data["refactor_done"] = "YES"
            # Verificar que todos os testes ainda passam
            result = self._run_all_tests()
            if result["all_passed"]:
                print(f"♻️  REFACTOR: Todos os testes continuam verdes")
                print(f"\n✅ Fase REFACTOR concluída")
                print(f"📝 Registrado como: Refactor Done = YES")
                print(f"\n💡 Nota: Se o Refactor Agent respondeu 'No refactoring needed',")
                print(f"   isso é NORMAL e esperado - significa que o código já estava limpo!")
            else:
                print(f"❌ ATENÇÃO: Refatoração quebrou testes!")
        
        self._save_state(state)
        self._update_csv(test_name, test_data)
        
    def collect_metrics(self):
        """Coleta métricas automaticamente (coverage + complexity)"""
        print(f"📊 Coletando métricas para {self.feature}...")
        
        # M4/M5: Coverage
        print("  → Executando coverage...")
        # M4/M5: Coverage
        print("  → Executando coverage...")
        subprocess.run([
            "python3", "-m", "pytest",
            "--cov=src",
            "--cov-branch",
            "--cov-report=json",
            "--cov-report=term-missing",
            "-q"
        ], cwd=self.base_dir)
        
        coverage_file = self.base_dir / "coverage.json"
        if coverage_file.exists():
            target = self.metrics_dir / f"coverage_{self.branch}_{self.feature}.json"
            coverage_file.rename(target)
            print(f"  ✅ Coverage salvo: {target}")
        
        # M6: Complexidade
        print("  → Calculando complexidade...")
        result = subprocess.run(
            ["radon", "cc", "src/domain/", "-a", "-s", "-j"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            complexity_file = self.metrics_dir / f"complexity_{self.branch}_{self.feature}.json"
            with open(complexity_file, 'w') as f:
                f.write(result.stdout)
            print(f"  ✅ Complexidade salva: {complexity_file}")
        
    def end_feature(self):
        """Finaliza feature e coleta métricas finais"""
        timestamp = datetime.now().isoformat()
        state = self._load_state()
        
        # Registrar fim no log de tempo
        with open(self.time_log, 'a') as f:
            f.write(f"END: {timestamp} # {self.feature}\n")
        
        # Coletar métricas finais
        self.collect_metrics()
        
        # Resumo
        print(f"\n✅ Feature '{self.feature}' concluída!")
        print(f"📊 Resumo:")
        print(f"  - Interações com IA: {state['interaction_count']}")
        print(f"  - Testes criados: {len(state['tests'])}")
        
        # Calcular Fail-to-Pass rate
        correct_red = sum(1 for t in state['tests'].values() if t.get('red_status') == 'FAIL')
        total = len(state['tests'])
        if total > 0:
            fail_to_pass_rate = (correct_red / total) * 100
            print(f"  - Fail-to-Pass Rate: {fail_to_pass_rate:.1f}%")
        
    def _load_state(self) -> dict:
        """Carrega estado atual"""
        if not self.state_file.exists():
            raise FileNotFoundError(
                f"Feature não iniciada. Execute: auto_log_cycle.py start {self.feature} {self.branch}"
            )
        with open(self.state_file, 'r') as f:
            return json.load(f)
    
    def _save_state(self, state: dict):
        """Salva estado"""
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)
    
    def _run_pytest(self, test_name: str = None) -> dict:
        """
        Executa pytest e retorna resultados.
        
        Returns:
            dict com 'passed', 'failed', 'errors', 'exit_code'
        """
        cmd = ["python3", "-m", "pytest", "tests/", "-v", "--tb=short"]
        if test_name:
            cmd.append(f"-k {test_name}")
        
        result = subprocess.run(
            cmd,
            cwd=self.base_dir,
            capture_output=True,
            text=True
        )
        
        return {
            "passed": result.returncode == 0,
            "failed": result.returncode != 0,
            "compile_error": "ERRORS" in result.stdout or "SyntaxError" in result.stdout,
            "output": result.stdout
        }
    
    def _run_all_tests(self) -> dict:
        """Executa todos os testes"""
        result = subprocess.run(
            ["python3", "-m", "pytest", "tests/", "-v"],
            cwd=self.base_dir,
            capture_output=True,
            text=True
        )
        return {"all_passed": result.returncode == 0}
    
    def _update_csv(self, test_name: str, test_data: dict):
        """Atualiza CSV com dados do teste"""
        timestamp = datetime.now().isoformat()
        
        # Ler CSV existente
        lines = []
        if self.tracking_csv.exists():
            with open(self.tracking_csv, 'r') as f:
                lines = f.readlines()
        
        # Procurar se teste já existe
        test_line_idx = None
        for i, line in enumerate(lines[1:], 1):  # Pular header
            if test_name in line:
                test_line_idx = i
                break
        
        # Criar nova linha
        new_line = (
            f"{self.feature},"
            f"{test_name},"
            f"{test_data.get('test_correct_first_try', '')},"
            f"{test_data.get('red_status', '')},"
            f"{test_data.get('green_status', '')},"
            f"{test_data.get('refactor_done', 'NO')},"
            f"{timestamp},"
            f"{self.branch}\n"
        )
        
        # Atualizar ou adicionar
        if test_line_idx:
            lines[test_line_idx] = new_line
        else:
            lines.append(new_line)
        
        # Escrever de volta
        with open(self.tracking_csv, 'w') as f:
            f.writelines(lines)


def main():
    parser = argparse.ArgumentParser(description="Auto-logger para ciclos TDD")
    parser.add_argument("action", choices=["start", "test", "implement", "refactor", "end", "metrics"])
    parser.add_argument("feature", help="Nome da feature (ex: accept-coins)")
    parser.add_argument("test_name", nargs="?", help="Nome do teste (ex: test_accept_nickel)")
    parser.add_argument("branch", help="Branch (ai-tdd ou conventional)")
    
    args = parser.parse_args()
    
    logger = TDDCycleLogger(args.feature, args.branch)
    
    if args.action == "start":
        logger.start_feature()
        
    elif args.action == "test":
        if not args.test_name:
            print("❌ Erro: test_name é obrigatório para action=test")
            sys.exit(1)
        print(f"🔴 Executando fase RED para {args.test_name}...")
        logger.log_test_phase(args.test_name, "RED")
        
    elif args.action == "implement":
        if not args.test_name:
            print("❌ Erro: test_name é obrigatório para action=implement")
            sys.exit(1)
        print(f"🟢 Executando fase GREEN para {args.test_name}...")
        logger.log_test_phase(args.test_name, "GREEN")
        
    elif args.action == "refactor":
        if not args.test_name:
            print("❌ Erro: test_name é obrigatório para action=refactor")
            sys.exit(1)
        print(f"♻️  Executando fase REFACTOR...")
        logger.log_test_phase(args.test_name, "REFACTOR")
        
    elif args.action == "metrics":
        logger.collect_metrics()
        
    elif args.action == "end":
        logger.end_feature()


if __name__ == "__main__":
    main()
