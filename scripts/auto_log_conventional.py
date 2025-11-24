#!/usr/bin/env python3
"""
Script de automação para coleta de métricas no workflow CONVENTIONAL.

Workflow Conventional:
1. IA gera código de produção primeiro
2. IA gera testes depois
3. Métricas coletadas automaticamente

Uso:
    python scripts/auto_log_conventional.py start <feature> conventional
    python scripts/auto_log_conventional.py implement <feature> conventional
    python scripts/auto_log_conventional.py test <feature> conventional
    python scripts/auto_log_conventional.py end <feature> conventional
"""

import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime
import csv


class ConventionalLogger:
    """Gerencia coleta automatizada de métricas no workflow Conventional."""
    
    def __init__(self, feature: str, branch: str):
        self.feature = feature
        self.branch = branch
        self.base_path = Path(__file__).parent.parent
        self.metrics_dir = self.base_path / "metrics"
        self.logs_dir = self.base_path / "logs"
        self.state_file = self.metrics_dir / f"state_{branch}_{feature}.json"
        
        # Criar diretórios se não existirem
        self.metrics_dir.mkdir(exist_ok=True)
        self.logs_dir.mkdir(exist_ok=True)
    
    def _load_state(self) -> dict:
        """Carrega estado atual do workflow."""
        if self.state_file.exists():
            with open(self.state_file, 'r') as f:
                return json.load(f)
        return None
    
    def _save_state(self, state: dict):
        """Salva estado do workflow."""
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)
    
    def _log_timestamp(self, event: str):
        """Registra timestamp (M8) no log de tempo."""
        time_log = self.logs_dir / f"time_{self.branch}.log"
        timestamp = datetime.now().isoformat()
        
        with open(time_log, 'a') as f:
            f.write(f"[{timestamp}] {self.feature} - {event}\n")
        
        return timestamp
    
    def _increment_interaction(self):
        """Incrementa contador de interações (M9)."""
        state = self._load_state()
        if state:
            state['interaction_count'] = state.get('interaction_count', 0) + 1
            self._save_state(state)
            return state['interaction_count']
        return 0
    
    def _run_pytest(self, test_name: str = None) -> dict:
        """
        Executa pytest e retorna resultados.
        
        Returns:
            dict com 'passed', 'failed', 'errors', 'exit_code'
        """
        cmd = ["pytest", "tests/", "-v", "--tb=short"]
        if test_name:
            cmd.append(f"-k {test_name}")
        
        result = subprocess.run(
            cmd,
            cwd=self.base_path,
            capture_output=True,
            text=True
        )
        
        output = result.stdout + result.stderr
        
        return {
            'exit_code': result.returncode,
            'passed': 'passed' in output.lower(),
            'failed': 'failed' in output.lower(),
            'errors': 'error' in output.lower(),
            'output': output
        }
    
    def _collect_coverage(self):
        """Coleta cobertura de código (M4/M5)."""
        print("📊 Coletando cobertura...")
        
        # Executar pytest com coverage
        result = subprocess.run(
            [
                "pytest",
                "tests/",
                "--cov=src",
                "--cov-report=json",
                "--cov-report=term"
            ],
            cwd=self.base_path,
            capture_output=True,
            text=True
        )
        
        # Mover coverage.json para metrics/
        coverage_src = self.base_path / ".coverage"
        coverage_json = self.base_path / "coverage.json"
        coverage_dest = self.metrics_dir / f"coverage_{self.branch}_{self.feature}.json"
        
        if coverage_json.exists():
            import shutil
            shutil.copy(coverage_json, coverage_dest)
            print(f"✅ Cobertura salva em {coverage_dest}")
            
            # Ler e mostrar resumo
            with open(coverage_json, 'r') as f:
                cov_data = json.load(f)
                line_cov = cov_data['totals']['percent_covered']
                print(f"📈 Cobertura de linhas: {line_cov:.1f}%")
        else:
            print("⚠️  Arquivo coverage.json não encontrado")
    
    def _collect_complexity(self):
        """Coleta complexidade ciclomática (M6)."""
        print("🔍 Calculando complexidade...")
        
        result = subprocess.run(
            ["radon", "cc", "src/", "-j"],
            cwd=self.base_path,
            capture_output=True,
            text=True
        )
        
        complexity_file = self.metrics_dir / f"complexity_{self.branch}_{self.feature}.json"
        
        with open(complexity_file, 'w') as f:
            f.write(result.stdout)
        
        print(f"✅ Complexidade salva em {complexity_file}")
        
        # Calcular média
        try:
            import json
            complexity_data = json.loads(result.stdout)
            all_scores = []
            for file_data in complexity_data.values():
                for item in file_data:
                    if isinstance(item, dict) and 'complexity' in item:
                        all_scores.append(item['complexity'])
            
            if all_scores:
                avg = sum(all_scores) / len(all_scores)
                print(f"📊 Complexidade média: {avg:.1f}")
        except:
            pass
    
    def start_feature(self):
        """
        Inicia workflow Conventional para uma feature.
        
        Conventional: Código primeiro, testes depois.
        """
        print(f"\n{'='*60}")
        print(f"🚀 INICIANDO FEATURE (Workflow CONVENTIONAL)")
        print(f"{'='*60}")
        print(f"Feature: {self.feature}")
        print(f"Branch: {self.branch}")
        print(f"Workflow: CODE-FIRST → TEST-AFTER")
        print(f"{'='*60}\n")
        
        # Verificar se já existe estado
        if self.state_file.exists():
            print(f"⚠️  Feature '{self.feature}' já iniciada!")
            response = input("Continuar mesmo assim? (y/n): ")
            if response.lower() != 'y':
                print("❌ Operação cancelada")
                return
        
        # Criar estado inicial
        timestamp = self._log_timestamp("START")
        state = {
            'feature': self.feature,
            'branch': self.branch,
            'workflow': 'conventional',
            'start_time': timestamp,
            'interaction_count': 0,
            'implementation_done': False,
            'tests_created': False,
            'implementation_timestamp': None,
            'tests_timestamp': None
        }
        self._save_state(state)
        
        # Criar arquivo de log de interações
        interactions_log = self.logs_dir / f"interactions_{self.branch}_{self.feature}.md"
        with open(interactions_log, 'w') as f:
            f.write(f"# Log de Interações - {self.feature} (Conventional)\n\n")
            f.write(f"**Iniciado em**: {timestamp}\n\n")
            f.write(f"**Workflow**: CODE-FIRST → TEST-AFTER\n\n")
            f.write("---\n\n")
        
        print("✅ Feature iniciada com sucesso!")
        print(f"📝 Estado salvo em: {self.state_file}")
        print(f"📋 Log de interações: {interactions_log}")
        print(f"\n🎯 PRÓXIMO PASSO: Pedir à IA para implementar a funcionalidade")
        print(f"   Depois execute: python scripts/auto_log_conventional.py implement {self.feature} {self.branch}\n")
    
    def log_implementation(self):
        """
        Registra fase de implementação (CODE-FIRST).
        
        Conventional: IA gera código de produção completo primeiro.
        """
        print(f"\n{'='*60}")
        print(f"💻 FASE: IMPLEMENTATION (CODE-FIRST)")
        print(f"{'='*60}\n")
        
        # Carregar estado
        state = self._load_state()
        if not state:
            print("❌ ERRO: Feature não iniciada!")
            print(f"   Execute primeiro: python scripts/auto_log_conventional.py start {self.feature} {self.branch}")
            return
        
        if state.get('implementation_done'):
            print("⚠️  Implementação já registrada anteriormente")
            response = input("Registrar novamente? (y/n): ")
            if response.lower() != 'y':
                return
        
        # Registrar timestamp
        timestamp = self._log_timestamp("IMPLEMENTATION")
        
        # Incrementar contador de interações
        interaction_count = self._increment_interaction()
        
        # Atualizar estado
        state['implementation_done'] = True
        state['implementation_timestamp'] = timestamp
        state['interaction_count'] = interaction_count
        self._save_state(state)
        
        # Atualizar log de interações
        interactions_log = self.logs_dir / f"interactions_{self.branch}_{self.feature}.md"
        with open(interactions_log, 'a') as f:
            f.write(f"### Interação {interaction_count} - [{timestamp}] - IMPLEMENTATION\n\n")
            f.write("**Tipo**: Implementação de código de produção\n\n")
            f.write("**Prompt** (exemplo):\n```\n")
            f.write(f"Implement the '{self.feature}' feature with complete functionality.\n")
            f.write("```\n\n")
            f.write("**Resposta**: [Copiar código gerado pela IA aqui]\n\n")
            f.write("---\n\n")
        
        print("✅ Implementação registrada!")
        print(f"📝 Interação #{interaction_count} registrada")
        print(f"🕒 Timestamp: {timestamp}")
        print(f"\n🎯 PRÓXIMO PASSO: Pedir à IA para gerar testes")
        print(f"   Depois execute: python scripts/auto_log_conventional.py test {self.feature} {self.branch}\n")
    
    def log_test_creation(self):
        """
        Registra criação de testes (TEST-AFTER).
        
        Conventional: IA gera testes APÓS código estar pronto.
        
        Verifica automaticamente:
        - M1: Test Correctness (testes compilam?)
        - Se testes passam (esperado: SIM, código já existe)
        """
        print(f"\n{'='*60}")
        print(f"🧪 FASE: TEST CREATION (TEST-AFTER)")
        print(f"{'='*60}\n")
        
        # Carregar estado
        state = self._load_state()
        if not state:
            print("❌ ERRO: Feature não iniciada!")
            return
        
        if not state.get('implementation_done'):
            print("⚠️  AVISO: Implementação ainda não registrada!")
            print("   No workflow Conventional, código vem ANTES dos testes.")
            response = input("Continuar mesmo assim? (y/n): ")
            if response.lower() != 'y':
                return
        
        if state.get('tests_created'):
            print("⚠️  Testes já registrados anteriormente")
            response = input("Registrar novamente? (y/n): ")
            if response.lower() != 'y':
                return
        
        # Registrar timestamp
        timestamp = self._log_timestamp("TEST_CREATION")
        
        # Incrementar interações
        interaction_count = self._increment_interaction()
        
        # Executar testes para verificar M1 (Test Correctness)
        print("🔍 Verificando testes automaticamente...")
        test_result = self._run_pytest()
        
        # Determinar M1: Test Correctness
        if test_result['errors']:
            test_correctness = "NO"
            print("❌ M1: Test Correctness = NO (erros de compilação/sintaxe)")
        else:
            test_correctness = "YES"
            print("✅ M1: Test Correctness = YES (testes compilam corretamente)")
        
        # Verificar se testes passam
        if test_result['passed'] and test_result['exit_code'] == 0:
            tests_status = "PASS"
            print("🟢 Testes PASSARAM (esperado no Conventional - código já existe)")
        else:
            tests_status = "FAIL"
            print("🔴 Testes FALHARAM (inesperado - verificar implementação)")
        
        # Atualizar estado
        state['tests_created'] = True
        state['tests_timestamp'] = timestamp
        state['test_correctness'] = test_correctness
        state['tests_status'] = tests_status
        state['interaction_count'] = interaction_count
        self._save_state(state)
        
        # Atualizar log de interações
        interactions_log = self.logs_dir / f"interactions_{self.branch}_{self.feature}.md"
        with open(interactions_log, 'a') as f:
            f.write(f"### Interação {interaction_count} - [{timestamp}] - TEST_CREATION\n\n")
            f.write("**Tipo**: Geração de testes (após código pronto)\n\n")
            f.write("**Prompt** (exemplo):\n```\n")
            f.write(f"Generate comprehensive tests for the '{self.feature}' feature.\n")
            f.write("```\n\n")
            f.write("**Resposta**: [Copiar testes gerados pela IA aqui]\n\n")
            f.write(f"**M1 - Test Correctness**: {test_correctness}\n\n")
            f.write(f"**Status dos testes**: {tests_status}\n\n")
            f.write("---\n\n")
        
        # Atualizar CSV de tracking
        self._update_csv(test_correctness, tests_status, timestamp)
        
        print(f"\n✅ Criação de testes registrada!")
        print(f"📝 Interação #{interaction_count} registrada")
        print(f"📊 M1 (Test Correctness): {test_correctness}")
        print(f"🎯 Status: {tests_status}")
        print(f"\n🎯 PRÓXIMO PASSO: Finalizar feature")
        print(f"   Execute: python scripts/auto_log_conventional.py end {self.feature} {self.branch}\n")
    
    def _update_csv(self, test_correctness: str, tests_status: str, timestamp: str):
        """Atualiza CSV com dados do Conventional."""
        csv_file = self.metrics_dir / "fail_to_pass_tracking.csv"
        
        # Ler CSV existente
        rows = []
        if csv_file.exists():
            with open(csv_file, 'r') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
        
        # Adicionar linha para Conventional
        # Nota: Conventional não tem ciclo RED-GREEN, então adaptamos
        new_row = {
            'feature': self.feature,
            'test_case': f"{self.feature}_conventional",
            'test_correct_first_try': test_correctness,
            'red_status': "N/A",  # Não aplicável (código já existe)
            'green_status': tests_status,
            'refactor_done': "N/A",  # Não aplicável no Conventional
            'timestamp': timestamp,
            'branch': self.branch
        }
        rows.append(new_row)
        
        # Escrever de volta
        with open(csv_file, 'w', newline='') as f:
            fieldnames = ['feature', 'test_case', 'test_correct_first_try', 
                         'red_status', 'green_status', 'refactor_done', 
                         'timestamp', 'branch']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        
        print(f"📝 CSV atualizado: {csv_file}")
    
    def end_feature(self):
        """
        Finaliza feature e coleta métricas finais.
        
        Coleta automaticamente:
        - M4/M5: Cobertura de código
        - M6: Complexidade ciclomática
        - M8: Tempo total
        """
        print(f"\n{'='*60}")
        print(f"🏁 FINALIZANDO FEATURE (Conventional)")
        print(f"{'='*60}\n")
        
        # Carregar estado
        state = self._load_state()
        if not state:
            print("❌ ERRO: Feature não iniciada!")
            return
        
        if not state.get('tests_created'):
            print("⚠️  AVISO: Testes ainda não foram criados!")
            response = input("Finalizar mesmo assim? (y/n): ")
            if response.lower() != 'y':
                return
        
        # Registrar timestamp final
        end_timestamp = self._log_timestamp("END")
        
        # Calcular tempo total (M8)
        start_time = datetime.fromisoformat(state['start_time'])
        end_time = datetime.fromisoformat(end_timestamp)
        total_seconds = (end_time - start_time).total_seconds()
        total_minutes = total_seconds / 60
        
        print(f"⏱️  Tempo total: {total_minutes:.1f} minutos")
        
        # Coletar métricas finais
        self._collect_coverage()  # M4/M5
        self._collect_complexity()  # M6
        
        # Gerar resumo
        print(f"\n{'='*60}")
        print(f"📊 RESUMO DA FEATURE: {self.feature}")
        print(f"{'='*60}")
        print(f"Workflow: CONVENTIONAL (Code-First)")
        print(f"Interações com IA: {state['interaction_count']}")
        print(f"Tempo total: {total_minutes:.1f} min")
        print(f"Test Correctness: {state.get('test_correctness', 'N/A')}")
        print(f"Status dos testes: {state.get('tests_status', 'N/A')}")
        print(f"{'='*60}\n")
        
        # Atualizar log de interações
        interactions_log = self.logs_dir / f"interactions_{self.branch}_{self.feature}.md"
        with open(interactions_log, 'a') as f:
            f.write(f"\n## 📊 RESUMO FINAL\n\n")
            f.write(f"- **Feature**: {self.feature}\n")
            f.write(f"- **Workflow**: Conventional (Code-First)\n")
            f.write(f"- **Início**: {state['start_time']}\n")
            f.write(f"- **Fim**: {end_timestamp}\n")
            f.write(f"- **Tempo total**: {total_minutes:.1f} minutos\n")
            f.write(f"- **Interações**: {state['interaction_count']}\n")
            f.write(f"- **Test Correctness**: {state.get('test_correctness', 'N/A')}\n")
            f.write(f"- **Status dos testes**: {state.get('tests_status', 'N/A')}\n")
        
        print("✅ Feature finalizada com sucesso!")
        print(f"\n📂 Arquivos gerados:")
        print(f"   - Estado: {self.state_file}")
        print(f"   - Log de interações: {interactions_log}")
        print(f"   - Cobertura: metrics/coverage_{self.branch}_{self.feature}.json")
        print(f"   - Complexidade: metrics/complexity_{self.branch}_{self.feature}.json")
        print(f"   - Tracking: metrics/fail_to_pass_tracking.csv")
        print()


def main():
    """Processa comandos da linha de comando."""
    
    if len(sys.argv) < 4:
        print("Uso:")
        print("  python scripts/auto_log_conventional.py start <feature> <branch>")
        print("  python scripts/auto_log_conventional.py implement <feature> <branch>")
        print("  python scripts/auto_log_conventional.py test <feature> <branch>")
        print("  python scripts/auto_log_conventional.py end <feature> <branch>")
        print()
        print("Exemplo:")
        print("  python scripts/auto_log_conventional.py start accept-coins conventional")
        print("  python scripts/auto_log_conventional.py implement accept-coins conventional")
        print("  python scripts/auto_log_conventional.py test accept-coins conventional")
        print("  python scripts/auto_log_conventional.py end accept-coins conventional")
        sys.exit(1)
    
    command = sys.argv[1]
    feature = sys.argv[2]
    branch = sys.argv[3]
    
    logger = ConventionalLogger(feature, branch)
    
    if command == "start":
        logger.start_feature()
    elif command == "implement":
        logger.log_implementation()
    elif command == "test":
        logger.log_test_creation()
    elif command == "end":
        logger.end_feature()
    else:
        print(f"❌ Comando desconhecido: {command}")
        print("Comandos válidos: start, implement, test, end")
        sys.exit(1)


if __name__ == "__main__":
    main()
