# Histórias de Usuário - Vending Machine Kata

**Sistema**: Máquina de Vendas (Interface CLI)  
**Versão**: 1.0  
**Data**: 23/11/2025

---

## 📋 Índice de Features

1. [Accept Coins](#feature-1-accept-coins)
2. [Select Product](#feature-2-select-product)
3. [Make Change](#feature-3-make-change)
4. [Return Coins](#feature-4-return-coins)
5. [Sold Out](#feature-5-sold-out)
6. [Exact Change Only](#feature-6-exact-change-only)
7. [Restock Inventory](#feature-7-restock-inventory)
8. [Collect Revenue](#feature-8-collect-revenue)
9. [Update Product Price](#feature-9-update-product-price)

---

## Feature 1: Accept Coins

### US1.1: Aceitar moeda de 5 centavos (nickel)

**User Story:**  
Como **cliente**, eu quero **inserir uma moeda de 5 centavos (nickel)**, para que **o valor seja adicionado ao meu saldo**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar o comando `INSERT NICKEL` **ENTÃO** o sistema **DEVE** adicionar $0.05 ao saldo atual
2. **QUANDO** o saldo for atualizado **ENTÃO** o sistema **DEVE** exibir o valor atual no formato `$X.XX`
3. **SE** o saldo anterior for $0.00 **ENTÃO** o sistema **DEVE** substituir a mensagem `INSERT COIN` pelo saldo atualizado
4. **QUANDO** o comando for case-insensitive (ex: `insert nickel`, `INSERT NICKEL`) **ENTÃO** o sistema **DEVE** processar corretamente

---

### US1.2: Aceitar moeda de 10 centavos (dime)

**User Story:**  
Como **cliente**, eu quero **inserir uma moeda de 10 centavos (dime)**, para que **o valor seja adicionado ao meu saldo**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar o comando `INSERT DIME` **ENTÃO** o sistema **DEVE** adicionar $0.10 ao saldo atual
2. **QUANDO** o saldo for atualizado **ENTÃO** o sistema **DEVE** exibir o valor atual no formato `$X.XX`
3. **SE** houver moedas previamente inseridas **ENTÃO** o sistema **DEVE** acumular os valores corretamente
4. **QUANDO** múltiplos dimes forem inseridos **ENTÃO** o sistema **DEVE** somar os valores progressivamente

---

### US1.3: Aceitar moeda de 25 centavos (quarter)

**User Story:**  
Como **cliente**, eu quero **inserir uma moeda de 25 centavos (quarter)**, para que **o valor seja adicionado ao meu saldo**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar o comando `INSERT QUARTER` **ENTÃO** o sistema **DEVE** adicionar $0.25 ao saldo atual
2. **QUANDO** o saldo for atualizado **ENTÃO** o sistema **DEVE** exibir o valor atual no formato `$X.XX`
3. **SE** diferentes tipos de moedas forem inseridas **ENTÃO** o sistema **DEVE** somar corretamente (ex: quarter + dime = $0.35)
4. **QUANDO** o valor atingir $1.00 ou mais **ENTÃO** o sistema **DEVE** exibir corretamente com duas casas decimais

---

### US1.4: Rejeitar moeda de 1 centavo (penny)

**User Story:**  
Como **vendedor**, eu quero **que moedas inválidas sejam rejeitadas**, para que **apenas moedas válidas sejam aceitas**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar o comando `INSERT PENNY` **ENTÃO** o sistema **DEVE** rejeitar a moeda
2. **QUANDO** uma moeda for rejeitada **ENTÃO** o sistema **NÃO DEVE** alterar o saldo atual
3. **SE** o saldo for $0.00 **ENTÃO** o sistema **DEVE** continuar exibindo `INSERT COIN`
4. **SE** houver saldo acumulado **ENTÃO** o sistema **DEVE** manter e exibir o valor existente
5. **QUANDO** uma moeda inválida for inserida **ENTÃO** o sistema **DEVE** colocar a moeda no retorno (coin return)

---

### US1.5: Exibir mensagem inicial

**User Story:**  
Como **cliente**, eu quero **ver uma mensagem clara quando não há dinheiro inserido**, para que **eu saiba que posso começar a inserir moedas**.

#### Critérios de Aceitação

1. **QUANDO** o sistema for iniciado **ENTÃO** o sistema **DEVE** exibir `INSERT COIN`
2. **SE** todas as moedas forem devolvidas **ENTÃO** o sistema **DEVE** voltar a exibir `INSERT COIN`
3. **SE** uma compra for concluída e o troco retornado **ENTÃO** o sistema **DEVE** exibir `INSERT COIN`

---

## Feature 2: Select Product

### US2.1: Selecionar e comprar cola ($1.00)

**User Story:**  
Como **cliente**, eu quero **comprar uma cola por $1.00**, para que **eu possa consumir o produto**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar `SELECT COLA` **E** houver $1.00 ou mais inserido **ENTÃO** o sistema **DEVE** dispensar o produto
2. **QUANDO** o produto for dispensado **ENTÃO** o sistema **DEVE** exibir `THANK YOU`
3. **QUANDO** o display for verificado novamente **ENTÃO** o sistema **DEVE** exibir `INSERT COIN`
4. **SE** o valor inserido for exatamente $1.00 **ENTÃO** o sistema **DEVE** zerar o saldo após a compra
5. **QUANDO** o comando for case-insensitive (ex: `select cola`, `SELECT COLA`) **ENTÃO** o sistema **DEVE** processar corretamente

---

### US2.2: Selecionar e comprar chips ($0.50)

**User Story:**  
Como **cliente**, eu quero **comprar chips por $0.50**, para que **eu possa consumir o produto**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar `SELECT CHIPS` **E** houver $0.50 ou mais inserido **ENTÃO** o sistema **DEVE** dispensar o produto
2. **QUANDO** o produto for dispensado **ENTÃO** o sistema **DEVE** exibir `THANK YOU`
3. **QUANDO** o display for verificado novamente **ENTÃO** o sistema **DEVE** exibir `INSERT COIN`
4. **SE** o valor inserido for exatamente $0.50 **ENTÃO** o sistema **DEVE** zerar o saldo após a compra

---

### US2.3: Selecionar e comprar candy ($0.65)

**User Story:**  
Como **cliente**, eu quero **comprar candy por $0.65**, para que **eu possa consumir o produto**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar `SELECT CANDY` **E** houver $0.65 ou mais inserido **ENTÃO** o sistema **DEVE** dispensar o produto
2. **QUANDO** o produto for dispensado **ENTÃO** o sistema **DEVE** exibir `THANK YOU`
3. **QUANDO** o display for verificado novamente **ENTÃO** o sistema **DEVE** exibir `INSERT COIN`
4. **SE** o valor inserido for exatamente $0.65 **ENTÃO** o sistema **DEVE** zerar o saldo após a compra

---

### US2.4: Exibir preço quando saldo insuficiente

**User Story:**  
Como **cliente**, eu quero **ser informado do preço quando não tenho dinheiro suficiente**, para que **eu saiba quanto mais preciso inserir**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar `SELECT COLA` **E** o saldo for menor que $1.00 **ENTÃO** o sistema **DEVE** exibir `PRICE $1.00`
2. **QUANDO** o usuário executar `SELECT CHIPS` **E** o saldo for menor que $0.50 **ENTÃO** o sistema **DEVE** exibir `PRICE $0.50`
3. **QUANDO** o usuário executar `SELECT CANDY` **E** o saldo for menor que $0.65 **ENTÃO** o sistema **DEVE** exibir `PRICE $0.65`
4. **QUANDO** o display for verificado novamente após exibir PRICE **E** houver saldo inserido **ENTÃO** o sistema **DEVE** exibir o saldo atual
5. **SE** não houver saldo inserido após exibir PRICE **ENTÃO** o sistema **DEVE** exibir `INSERT COIN`
6. **QUANDO** mensagem PRICE for exibida **ENTÃO** o sistema **NÃO DEVE** dispensar o produto ou alterar o saldo

---

## Feature 3: Make Change

### US3.1: Retornar troco correto

**User Story:**  
Como **cliente**, eu quero **receber troco quando pago mais que o preço do produto**, para que **eu não perca dinheiro**.

#### Critérios de Aceitação

1. **QUANDO** o usuário comprar CHIPS por $0.50 **E** tiver inserido $0.75 **ENTÃO** o sistema **DEVE** retornar $0.25 no coin return
2. **QUANDO** o usuário comprar CANDY por $0.65 **E** tiver inserido $1.00 **ENTÃO** o sistema **DEVE** retornar $0.35 no coin return
3. **QUANDO** o usuário comprar COLA por $1.00 **E** tiver inserido $1.25 **ENTÃO** o sistema **DEVE** retornar $0.25 no coin return
4. **SE** o valor inserido for exatamente igual ao preço **ENTÃO** o sistema **NÃO DEVE** retornar troco
5. **QUANDO** troco for retornado **ENTÃO** o sistema **DEVE** zerar o saldo após a compra
6. **QUANDO** o produto for dispensado com troco **ENTÃO** o sistema **DEVE** exibir `THANK YOU` antes de retornar ao `INSERT COIN`

---

### US3.2: Calcular troco com precisão decimal

**User Story:**  
Como **vendedor**, eu quero **que o troco seja calculado com precisão**, para que **não haja erros de arredondamento**.

#### Critérios de Aceitação

1. **QUANDO** o troco for calculado **ENTÃO** o sistema **DEVE** usar aritmética de ponto fixo ou inteiros (centavos)
2. **SE** o troco resultar em $0.01 **ENTÃO** o sistema **DEVE** retornar exatamente 1 centavo
3. **QUANDO** múltiplas moedas forem usadas para troco **ENTÃO** o sistema **DEVE** garantir que a soma seja exata
4. **SE** o cálculo for $1.00 - $0.65 **ENTÃO** o sistema **DEVE** retornar exatamente $0.35

---

## Feature 4: Return Coins

### US4.1: Retornar moedas inseridas

**User Story:**  
Como **cliente**, eu quero **ter meu dinheiro de volta**, para que **eu possa mudar de ideia sobre comprar**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar `RETURN COINS` **ENTÃO** o sistema **DEVE** retornar todas as moedas inseridas no coin return
2. **QUANDO** as moedas forem retornadas **ENTÃO** o sistema **DEVE** zerar o saldo
3. **QUANDO** o saldo for zerado **ENTÃO** o sistema **DEVE** exibir `INSERT COIN`
4. **SE** não houver moedas inseridas **ENTÃO** o sistema **DEVE** manter `INSERT COIN` e não fazer nada
5. **QUANDO** o comando for executado **ENTÃO** o sistema **NÃO DEVE** afetar o estoque de produtos

---

### US4.2: Cancelar transação sem afetar máquina

**User Story:**  
Como **cliente**, eu quero **cancelar minha compra sem afetar o estado da máquina**, para que **outros clientes não sejam impactados**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar `RETURN COINS` após ver `PRICE` **ENTÃO** o sistema **DEVE** retornar o saldo e voltar a `INSERT COIN`
2. **SE** o usuário retornar moedas após produto estar SOLD OUT **ENTÃO** o sistema **NÃO DEVE** alterar o status de estoque
3. **QUANDO** moedas forem retornadas **ENTÃO** o sistema **DEVE** manter os preços dos produtos inalterados

---

## Feature 5: Sold Out

### US5.1: Exibir mensagem de produto esgotado

**User Story:**  
Como **cliente**, eu quero **ser informado quando um produto está esgotado**, para que **eu possa escolher outro item**.

#### Critérios de Aceitação

1. **QUANDO** o usuário executar `SELECT COLA` **E** o estoque de COLA for zero **ENTÃO** o sistema **DEVE** exibir `SOLD OUT`
2. **QUANDO** o usuário executar `SELECT CHIPS` **E** o estoque de CHIPS for zero **ENTÃO** o sistema **DEVE** exibir `SOLD OUT`
3. **QUANDO** o usuário executar `SELECT CANDY` **E** o estoque de CANDY for zero **ENTÃO** o sistema **DEVE** exibir `SOLD OUT`
4. **QUANDO** o display for verificado novamente após SOLD OUT **E** houver saldo inserido **ENTÃO** o sistema **DEVE** exibir o saldo atual
5. **SE** não houver saldo inserido após SOLD OUT **ENTÃO** o sistema **DEVE** exibir `INSERT COIN`

---

### US5.2: Prevenir venda de produto esgotado

**User Story:**  
Como **vendedor**, eu quero **que produtos esgotados não sejam vendidos**, para que **o cliente não seja enganado**.

#### Critérios de Aceitação

1. **QUANDO** um produto estiver SOLD OUT **E** o cliente tiver saldo suficiente **ENTÃO** o sistema **NÃO DEVE** dispensar o produto
2. **QUANDO** SOLD OUT for exibido **ENTÃO** o sistema **NÃO DEVE** deduzir dinheiro do saldo
3. **SE** o cliente inserir mais dinheiro após SOLD OUT **ENTÃO** o sistema **DEVE** acumular normalmente
4. **QUANDO** o cliente executar RETURN COINS após SOLD OUT **ENTÃO** o sistema **DEVE** retornar todo o saldo

---

### US5.3: Inicializar estoque padrão

**User Story:**  
Como **sistema**, eu quero **ter um estoque inicial configurável**, para que **a máquina possa operar desde o início**.

#### Critérios de Aceitação

1. **QUANDO** a máquina for iniciada **ENTÃO** o sistema **DEVE** ter um estoque inicial padrão (ex: 5 unidades de cada produto)
2. **SE** o estoque não for especificado **ENTÃO** o sistema **DEVE** assumir valores padrão
3. **QUANDO** um produto for vendido **ENTÃO** o sistema **DEVE** decrementar o estoque em 1 unidade

---

## Feature 6: Exact Change Only

### US6.1: Exibir aviso de troco exato

**User Story:**  
Como **cliente**, eu quero **saber quando é necessário troco exato**, para que **eu possa decidir se consigo comprar antes de inserir dinheiro**.

#### Critérios de Aceitação

1. **QUANDO** a máquina não puder fazer troco para NENHUM produto disponível **ENTÃO** o sistema **DEVE** exibir `EXACT CHANGE ONLY` ao invés de `INSERT COIN`
2. **SE** a máquina tiver moedas suficientes para fazer troco **ENTÃO** o sistema **DEVE** exibir `INSERT COIN` normalmente
3. **QUANDO** o cliente inserir dinheiro com EXACT CHANGE ONLY ativo **ENTÃO** o sistema **DEVE** exibir o saldo normalmente
4. **SE** o cliente comprar com valor exato durante EXACT CHANGE ONLY **ENTÃO** o sistema **DEVE** processar a compra normalmente

---

### US6.2: Verificar capacidade de troco dinamicamente

**User Story:**  
Como **sistema**, eu quero **verificar dinamicamente se posso fazer troco**, para que **a mensagem EXACT CHANGE ONLY seja precisa**.

#### Critérios de Aceitação

1. **QUANDO** moedas forem adicionadas ao banco de troco (após vendas) **ENTÃO** o sistema **DEVE** reavaliar se pode fazer troco
2. **SE** o banco de troco ficar vazio após uma venda **ENTÃO** o sistema **DEVE** ativar EXACT CHANGE ONLY
3. **QUANDO** técnico coletar receita **ENTÃO** o sistema **DEVE** reavaliar capacidade de troco
4. **SE** a máquina puder fazer troco para PELO MENOS UM produto **ENTÃO** o sistema **NÃO DEVE** exibir EXACT CHANGE ONLY

---

### US6.3: Permitir compras com valor exato

**User Story:**  
Como **cliente**, eu quero **poder comprar com valor exato mesmo quando a máquina não tem troco**, para que **eu ainda possa usar a máquina**.

#### Critérios de Aceitação

1. **QUANDO** EXACT CHANGE ONLY estiver ativo **E** cliente inserir exatamente $1.00 **E** selecionar COLA **ENTÃO** o sistema **DEVE** dispensar o produto
2. **QUANDO** EXACT CHANGE ONLY estiver ativo **E** cliente inserir exatamente $0.50 **E** selecionar CHIPS **ENTÃO** o sistema **DEVE** dispensar o produto
3. **SE** cliente inserir mais que o preço durante EXACT CHANGE ONLY **ENTÃO** o sistema **DEVE** processar normalmente mas NÃO retornar troco

---

## Feature 7: Restock Inventory

### US7.1: Reabastecer estoque de produto específico

**User Story:**  
Como **técnico de manutenção**, eu quero **reabastecer o estoque de um produto específico**, para que **a máquina possa voltar a vender itens esgotados**.

#### Critérios de Aceitação

1. **QUANDO** o técnico executar `SERVICE RESTOCK COLA` **ENTÃO** o sistema **DEVE** incrementar o estoque de COLA em 5 unidades
2. **QUANDO** o técnico executar `SERVICE RESTOCK CHIPS` **ENTÃO** o sistema **DEVE** incrementar o estoque de CHIPS em 5 unidades
3. **QUANDO** o técnico executar `SERVICE RESTOCK CANDY` **ENTÃO** o sistema **DEVE** incrementar o estoque de CANDY em 5 unidades
4. **SE** um produto estiver SOLD OUT **E** for reabastecido **ENTÃO** o sistema **NÃO DEVE** mais exibir SOLD OUT para esse produto
5. **QUANDO** comando for case-insensitive **ENTÃO** o sistema **DEVE** processar corretamente

---

### US7.2: Confirmar reabastecimento

**User Story:**  
Como **técnico de manutenção**, eu quero **ver confirmação do reabastecimento**, para que **eu saiba que a operação foi bem-sucedida**.

#### Critérios de Aceitação

1. **QUANDO** reabastecimento for bem-sucedido **ENTÃO** o sistema **DEVE** exibir mensagem de confirmação (ex: `RESTOCKED COLA`)
2. **SE** produto não existir **ENTÃO** o sistema **DEVE** exibir mensagem de erro (ex: `INVALID PRODUCT`)
3. **QUANDO** reabastecimento for concluído **ENTÃO** o sistema **DEVE** retornar ao estado de display anterior

---

### US7.3: Reabastecimento não afeta transação atual

**User Story:**  
Como **técnico de manutenção**, eu quero **que reabastecimento não afete clientes**, para que **não haja interferência nas compras**.

#### Critérios de Aceitação

1. **SE** houver dinheiro inserido pelo cliente **E** técnico reabastecer **ENTÃO** o sistema **DEVE** manter o saldo do cliente
2. **QUANDO** técnico reabastecer durante transação **ENTÃO** o sistema **NÃO DEVE** alterar o display do cliente
3. **SE** produto for reabastecido **ENTÃO** o sistema **DEVE** permitir compra imediatamente

---

## Feature 8: Collect Revenue

### US8.1: Coletar receita acumulada

**User Story:**  
Como **técnico de manutenção**, eu quero **coletar a receita acumulada**, para que **o dinheiro das vendas seja extraído**.

#### Critérios de Aceitação

1. **QUANDO** o técnico executar `SERVICE COLLECT` **ENTÃO** o sistema **DEVE** retornar o valor total de vendas acumuladas
2. **QUANDO** receita for coletada **ENTÃO** o sistema **DEVE** exibir o valor coletado (ex: `COLLECTED $5.75`)
3. **QUANDO** receita for coletada **ENTÃO** o sistema **DEVE** zerar o contador de receita
4. **SE** não houver receita acumulada **ENTÃO** o sistema **DEVE** exibir `COLLECTED $0.00`

---

### US8.2: Manter banco de troco separado

**User Story:**  
Como **técnico de manutenção**, eu quero **que o banco de troco seja preservado**, para que **a máquina possa continuar fazendo troco**.

#### Critérios de Aceitação

1. **QUANDO** receita for coletada **ENTÃO** o sistema **NÃO DEVE** remover moedas do banco de troco
2. **SE** máquina tiver $10 em troco e $5 em receita **ENTÃO** `SERVICE COLLECT` **DEVE** retornar apenas $5
3. **QUANDO** receita for coletada **ENTÃO** o sistema **DEVE** reavaliar status de EXACT CHANGE ONLY

---

### US8.3: Coleta não afeta transação atual

**User Story:**  
Como **técnico de manutenção**, eu quero **que coleta não interfira com clientes**, para que **compras em andamento não sejam afetadas**.

#### Critérios de Aceitação

1. **SE** cliente tiver dinheiro inserido **E** técnico coletar receita **ENTÃO** o sistema **DEVE** manter saldo do cliente
2. **QUANDO** técnico coletar receita **ENTÃO** o sistema **NÃO DEVE** afetar preços ou estoque
3. **QUANDO** receita for coletada **ENTÃO** o sistema **DEVE** retornar ao display anterior

---

## Feature 9: Update Product Price

### US9.1: Atualizar preço de produto

**User Story:**  
Como **técnico de manutenção**, eu quero **atualizar o preço de um produto**, para que **os preços reflitam mudanças de mercado**.

#### Critérios de Aceitação

1. **QUANDO** o técnico executar `SERVICE PRICE COLA 1.25` **ENTÃO** o sistema **DEVE** atualizar o preço da COLA para $1.25
2. **QUANDO** o técnico executar `SERVICE PRICE CHIPS 0.75` **ENTÃO** o sistema **DEVE** atualizar o preço de CHIPS para $0.75
3. **QUANDO** o técnico executar `SERVICE PRICE CANDY 0.85` **ENTÃO** o sistema **DEVE** atualizar o preço de CANDY para $0.85
4. **SE** preço for inválido (negativo ou zero) **ENTÃO** o sistema **DEVE** exibir erro (ex: `INVALID PRICE`)
5. **QUANDO** comando for case-insensitive **ENTÃO** o sistema **DEVE** processar corretamente

---

### US9.2: Novo preço aplicado imediatamente

**User Story:**  
Como **técnico de manutenção**, eu quero **que novos preços sejam aplicados imediatamente**, para que **mudanças sejam efetivas sem reiniciar**.

#### Critérios de Aceitação

1. **SE** cliente tiver dinheiro inserido **E** preço for atualizado **ENTÃO** o sistema **DEVE** aplicar novo preço imediatamente
2. **QUANDO** cliente selecionar produto após atualização de preço **E** saldo for insuficiente **ENTÃO** o sistema **DEVE** exibir `PRICE` com novo valor
3. **SE** cliente já tiver saldo suficiente para novo preço (mais alto) **ENTÃO** o sistema **DEVE** dispensar produto
4. **QUANDO** preço for reduzido **E** cliente já tiver saldo suficiente **ENTÃO** o sistema **DEVE** permitir compra e retornar troco se aplicável

---

### US9.3: Confirmar atualização de preço

**User Story:**  
Como **técnico de manutenção**, eu quero **ver confirmação da atualização de preço**, para que **eu saiba que a operação foi bem-sucedida**.

#### Critérios de Aceitação

1. **QUANDO** preço for atualizado com sucesso **ENTÃO** o sistema **DEVE** exibir confirmação (ex: `PRICE UPDATED: COLA $1.25`)
2. **SE** produto não existir **ENTÃO** o sistema **DEVE** exibir erro (ex: `INVALID PRODUCT`)
3. **QUANDO** atualização for concluída **ENTÃO** o sistema **DEVE** retornar ao display anterior

---

## Feature 10: CLI Interface & System

### US10.1: Processar comandos case-insensitive

**User Story:**  
Como **cliente**, eu quero **digitar comandos em qualquer case**, para que **a interface seja mais flexível**.

#### Critérios de Aceitação

1. **QUANDO** usuário digitar `insert nickel`, `INSERT NICKEL`, ou `InSeRt NiCkEl` **ENTÃO** o sistema **DEVE** processar identicamente
2. **QUANDO** usuário digitar `select cola`, `SELECT COLA`, ou `SeLeCt CoLa` **ENTÃO** o sistema **DEVE** processar identicamente
3. **QUANDO** comandos de serviço forem usados em qualquer case **ENTÃO** o sistema **DEVE** processar corretamente

---

### US10.2: Exibir mensagem de comando inválido

**User Story:**  
Como **usuário**, eu quero **ser informado quando um comando é inválido**, para que **eu saiba que cometi um erro**.

#### Critérios de Aceitação

1. **QUANDO** usuário digitar comando não reconhecido **ENTÃO** o sistema **DEVE** exibir `INVALID COMMAND`
2. **QUANDO** comando inválido for detectado **ENTÃO** o sistema **NÃO DEVE** alterar estado da máquina
3. **QUANDO** erro for exibido **ENTÃO** o sistema **DEVE** retornar ao display anterior na próxima verificação

---

### US10.3: Terminar aplicação

**User Story:**  
Como **usuário**, eu quero **poder sair da aplicação**, para que **eu possa encerrar o programa**.

#### Critérios de Aceitação

1. **QUANDO** usuário digitar `EXIT` **ENTÃO** o sistema **DEVE** encerrar a aplicação
2. **SE** houver dinheiro inserido **E** usuário executar EXIT **ENTÃO** o sistema **DEVE** retornar as moedas antes de sair
3. **QUANDO** aplicação encerrar **ENTÃO** o sistema **DEVE** exibir mensagem de despedida (ex: `GOODBYE`)

---

### US10.4: Exibir display após cada comando

**User Story:**  
Como **usuário**, eu quero **ver o status da máquina após cada comando**, para que **eu saiba o resultado da minha ação**.

#### Critérios de Aceitação

1. **QUANDO** qualquer comando for executado **ENTÃO** o sistema **DEVE** exibir o estado atual do display
2. **SE** comando resultar em mensagem temporária (THANK YOU, PRICE, SOLD OUT) **ENTÃO** o sistema **DEVE** exibi-la
3. **QUANDO** próximo comando for executado após mensagem temporária **ENTÃO** o sistema **DEVE** retornar ao display normal

---

## 📊 Resumo Estatístico

| Feature | Número de User Stories |
|---------|------------------------|
| Accept Coins | 5 |
| Select Product | 4 |
| Make Change | 2 |
| Return Coins | 2 |
| Sold Out | 3 |
| Exact Change Only | 3 |
| Restock Inventory | 3 |
| Collect Revenue | 3 |
| Update Product Price | 3 |
| CLI Interface & System | 4 |
| **TOTAL** | **32** |

---

## 🎯 Ordem de Implementação Sugerida

### Prioridade 1 (MVP - Funcionalidade Básica)
1. **Accept Coins** (US1.1 → US1.5) - Base do sistema
2. **Select Product** (US2.1 → US2.4) - Compra básica
3. **CLI Interface** (US10.1, US10.2, US10.4) - Interface funcional

### Prioridade 2 (Funcionalidade Completa de Cliente)
4. **Make Change** (US3.1 → US3.2) - Troco
5. **Return Coins** (US4.1 → US4.2) - Cancelamento
6. **Sold Out** (US5.1 → US5.3) - Gestão de estoque

### Prioridade 3 (Funcionalidade Avançada)
7. **Exact Change Only** (US6.1 → US6.3) - Lógica de troco complexa

### Prioridade 4 (Funcionalidade de Manutenção)
8. **Restock Inventory** (US7.1 → US7.3) - Reabastecimento
9. **Collect Revenue** (US8.1 → US8.3) - Coleta de receita
10. **Update Product Price** (US9.1 → US9.3) - Atualização de preços

### Prioridade 5 (Finalização)
11. **CLI Exit** (US10.3) - Encerramento gracioso

---

## 💡 Notas de Implementação

### Convenções de Nomenclatura
- Moedas: `nickel`, `dime`, `quarter`, `penny` (lowercase no código)
- Produtos: `cola`, `chips`, `candy` (lowercase no código)
- Comandos CLI: Case-insensitive na entrada do usuário

### Valores Monetários
- **Usar inteiros (centavos)** internamente para evitar problemas de ponto flutuante
- Converter para formato `$X.XX` apenas no display
- Exemplos: $0.50 = 50 centavos, $1.00 = 100 centavos

### Estados de Display
- `INSERT COIN` - Estado inicial/sem dinheiro
- `$X.XX` - Saldo atual
- `THANK YOU` - Compra bem-sucedida (temporário)
- `PRICE $X.XX` - Saldo insuficiente (temporário)
- `SOLD OUT` - Produto esgotado (temporário)
- `EXACT CHANGE ONLY` - Sem troco disponível

### Estoque Inicial Sugerido
- COLA: 5 unidades
- CHIPS: 5 unidades
- CANDY: 5 unidades

### Banco de Troco Inicial Sugerido
- Iniciar com quantidade razoável de moedas para fazer troco (ex: 10 quarters, 10 dimes, 10 nickels)

---

**Documento criado para POC - TDD vs Conventional Development**  
**Este documento serve como base para ambas as abordagens de implementação**
