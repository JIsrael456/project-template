# Guia de qualidade e Clean Code

## Geral
- Nomes significativos, responsabilidades claras e funções pequenas quando fizer sentido.
- Prefira soluções simples (KISS); evite duplicação de regras (DRY) e abstrações prematuras (YAGNI).
- Comente decisões e restrições, não instruções óbvias.
- Não capture erros silenciosamente; documente entradas, saídas e falhas.

## SQL
- Formate cláusulas e joins em linhas distintas; use aliases descritivos.
- Declare colunas necessárias, granularidade, regras de negócio e tratamento de NULL.
- Valide chaves, duplicidades, cardinalidade de joins e totais de controle.
- Parametrize entradas externas; não concatene SQL com dados não confiáveis.
- Informe o dialeto e use transações para alterações quando apropriado.

## Python e automação
- Use snake_case, funções coesas, ambientes isolados e dependências declaradas.
- Separe configuração, lógica e I/O; use logging sem segredos.
- Adicione testes para casos normais, limites e falhas; considere Ruff e Pytest quando aplicáveis.

## BI e infraestrutura
- Documente métricas, filtros, granularidade e fontes; valide totais.
- Registre topologia, versões, pré-requisitos, comandos e procedimentos de rollback.
- Use dados sintéticos ou anonimizados e menor privilégio.

## Definition of Done
- Critérios de aceite atendidos; testes relevantes executados.
- Documentação reproduzível; sem segredos; revisão do diff concluída.
- Limitações e resultados registrados.
