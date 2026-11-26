# Guia de desenvolvimento

1. Abra uma issue com objetivo e critérios de aceite.
2. Crie uma branch a partir de main: feature/nome, fix/nome ou docs/nome.
3. Faça alterações pequenas e coesas; valide localmente.
4. Abra um pull request, revise o diff e aguarde os checks.
5. Faça merge e encerre a issue.

## Commits
Use Conventional Commits: tipo(escopo): descrição.
Exemplos: feat(sql): add sales metrics; fix(etl): handle null values; docs: explain schema.
Tipos: feat, fix, docs, refactor, test, ci, chore, style, perf.
Não crie commits artificiais nem misture alterações sem relação.

## Releases
Quando houver uma versão distribuível, use SemVer: MAJOR.MINOR.PATCH. Mudanças incompatíveis incrementam MAJOR; funcionalidades compatíveis, MINOR; correções compatíveis, PATCH. Atualize CHANGELOG.md.

## Revisão
Verifique legibilidade, segurança, testes, documentação e critérios de aceite. Consulte docs/clean-code.md.
