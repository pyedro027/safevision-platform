# Continuidade para o próximo agente

## Estabilização e auditoria · 13/12/2026

Leia primeiro [o parecer e os 30 critérios](AUDITORIA_FINAL.md), [os defeitos](RELATORIO_DE_BUGS.md), [as regressões](REGRESSION_TESTS.md) e [as medidas](PERFORMANCE_FINAL.md). A branch `maintenance/final-qa-stabilization` parte de `8f58216`. O [PR #16](https://github.com/pyedro027/safevision-platform/pull/16) é rascunho sobre a branch do PR #15. A [prévia isolada do código](https://safevision-platform-eyxmdtqvo-pyedros-projects.vercel.app/) usa o modo visitante. O código da aplicação está em `7ea1e60`. Os commits posteriores desta revisão contêm exclusivamente testes e documentação.

O proprietário confirmou previamente o funcionamento físico da [Recovery](https://safevision-quest2-recovery.vercel.app/vr/index.html). Isso atualiza a pendência histórica de 02/12 apenas para aquela implantação. A nova candidata passou na emulação. Não promover nem substituir ambientes. Primeiro conferir o SHA do PR, o modo de contas da prévia e os aliases. Repetir no Quest físico o roteiro dedicado e validar Auth com identidades autorizadas em ambiente isolado antes de uma decisão de publicação. As pranchas continuam locais, a sincronização de inspeções está desligada e a migração 20261122003740 permanece local. Não atualizar Babylon nem expor documentos ou logs privados.

## Recuperação WebXR e arquivos-base · 02/12/2026

Use [o candidato de recuperação](https://safevision-quest2-recovery.vercel.app/vr/index.html), commit publicado `06fda251e1ba29c9cc03ae538827164671eab5dc`. A V03 publicada no Sites apresentou imagem no Quest 2 físico. O primeiro candidato `3836a7c` apresentou preto nos dois olhos apesar do render registrado. O candidato de recuperação aplica as opções da camada da V03 e mantém o GLB, o painel e os controles atuais. O teste de piso e cubos compartilha o caminho XR. O Quest físico ainda precisa confirmar imagem, navegação sentada, menu e reentrada.

O build local da Clínica ÁUREA já inclui os PDFs do inventário da Etapa 6, fornecidos via `SAFEVISION_DEMO_PDF_DIR`. O ambiente público do Quest é separado dos arquivos-base. A divulgação dos PDFs depende de autorização. [Relatório e roteiro de ensaio](RELATORIO_RECUPERACAO_WEBXR_E_DOCUMENTOS.md).

## WebXR no Quest 2 · 25/11/2026

O candidato público da Clínica ÁUREA passou no ensaio emulado e aguarda uma tentativa física. Use [a entrada única do Quest](https://safevision-quest2.vercel.app/vr/index.html). Peça a visualização da clínica, giro da cabeça, movimento com o analógico esquerdo, rotação com o direito e saída. Em caso de falha, leia o diagnóstico que o titular copiar na própria página.

O [PR #14](https://github.com/pyedro027/safevision-platform/pull/14) está em rascunho na branch `hotfix/quest2-webxr`. A Vercel hospeda o commit do candidato `3836a7cf6f52e0ceea7ade08618d1d0b5fcc48d4` no projeto isolado `safevision-quest2`, deploy `dpl_CcgXJRrDPs6MesacX4ibE7Rr4bBc`. A produção oficial segue no deploy `dpl_GMNshJsxQSfVrfuXHdneEgMui9RC`, commit `0084398b4f55948d2c731c2eb88fd7fc57eebc22`. Mantenha o PR em rascunho até a confirmação física.

Consulte o [relatório A–K](RELATORIO_QUEST2_WEBXR.md), os [50 critérios](qa-quest2.json) e o [registro de sessão HTTPS](evidencias-quest2/webxr-https.json). Preserve os 42 arquivos, os sete segmentos, R01–R05, a rota convencional, os dados e a configuração Supabase. O build de homologação não carrega a configuração de contas. Caso a imagem falhe, compare os eventos de sessão, primeiro callback XR, primeiro frame da cena e contexto WebGL antes de alterar o motor ou o modelo.

## Demonstration Edition · Missão 16

Branch `feature/demonstration-edition-v1`, derivada de `b7af326`. A entrega pode ser revisada no [PR #13](https://github.com/pyedro027/safevision-platform/pull/13). Acesse [a apresentação local](http://127.0.0.1:4181/#apresentacao) ou [o modelo](http://127.0.0.1:4181/#explorar?de=inicio). A partir da raiz do repositório, `python scripts/servir-demonstracao.py` inicia a distribuição pronta em loopback.

[Relatório A–K](RELATORIO_MISSAO_16.md) · [Testes e evidências](QA_MISSAO_16.md).

Último commit funcional f4ac198. Obtenha o HEAD documental em git rev-parse origin/feature/demonstration-edition-v1. A primeira ação é a revisão do titular. Quest 2 físico e homologação remota continuam pendentes.


SAFEVISION 3D usa a Clínica ÁUREA como demonstração acadêmica de inspeção de riscos pré-documentados. Use a importação da Versão C como base de regressão e consulte o PR de preparação #1 quando consolidar a proposta de plataforma. A arquitetura real é estática e usa Babylon.js. Os cinco casos são R01 circulação, R02 rota de saída, R03 acessibilidade, R04 janela e pilar e R05 tubulação e viga.

O código e os sete segmentos estão em `apps/viewer`. Sirva essa pasta como raiz por HTTP local e HTTPS em um dispositivo externo. Consulte [os comandos](INSTRUCOES_EXECUCAO.md), [a arquitetura](ARQUITETURA.md), [o inventário](INVENTARIO_VERSAO_C.md) e [as evidências de teste](RELATORIO_TESTES.md).

Preserve a geometria da clínica, os dois estados de cada risco, as fichas, os 270 colisores, as 24 portas, os caminhos relativos e o fluxo de entrada XR. Faça mudanças em branch separada. Inicie a V1 pela consolidação dos dois PRs e pela prévia estática com verificação de regressão. Defina o modelo de autorização e armazenamento antes de integrar Auth e upload. O teste físico continua pendente e precisa cobrir conforto, controles, painel e estabilidade no Quest 2.

O PR #3 reúne os históricos. Esta branch adiciona dashboard e migração testados localmente, mantendo a distribuição original. Para retomar, confira o plano e diretório da prévia conforme [VERCEL_DEPLOYMENT](VERCEL_DEPLOYMENT.md). Identifique o projeto Supabase dedicado e aplique a migração apenas nesse destino. A seguir, execute fluxos reais de sessão e RLS conforme [SUPABASE_SETUP](SUPABASE_SETUP.md). Ainda não há URL de prévia nem dados remotos configurados.

## Ponto de retomada de 21/11/2026

| Revisão | Branch e commits | Estado conferido |
|---|---|---|
| [PR #3 — fundação](https://github.com/pyedro027/safevision-platform/pull/3) | `integration/platform-v1-foundation`, `2249233` e `d92c93d` | Rascunho aberto para `main`. Cinco conflitos em documentação e regras Git foram resolvidos. |
| [PR #4 — dashboard e dados](https://github.com/pyedro027/safevision-platform/pull/4) | `feature/platform-v1-projects`, `e96b957` e `303240a` | Rascunho aberto para a branch do PR #3. Não integrado à main. |

[PR #1](https://github.com/pyedro027/safevision-platform/pull/1) e [PR #2](https://github.com/pyedro027/safevision-platform/pull/2) são as referências históricas da preparação e da Versão C.

- **Aplicação.** `apps/platform/` é o dashboard. Rode `node scripts/build-platform.mjs` e sirva `dist/`. `/clinica/` é uma cópia intacta do visualizador. `SUPABASE_URL` e `SUPABASE_PUBLISHABLE_KEY` habilitam o serviço de contas em um ambiente configurado.
- **Integridade.** A Versão C tem 42 arquivos. Os sete segmentos recompõem 113.018.368 bytes, SHA-256 `911f6af402a19aca8b6825ab6df840b56d3100089cbb69e4c0d4a705588402f0`. `tests/integridade.py` confere os hashes e `tests/motor.mjs` cobre seis casos do motor.
- **Testes.** `docs/qa-integracao.json` registra a rodada em Chrome com GPU, navegação, uma porta pela API e cinco alternâncias PROB/CORR. `tests/platform_browser.py` verifica o dashboard com API simulada. `tests/rls.mjs` aplica a migração em PostgreSQL/PGlite e verifica isolamento, CRUD, histórico e acesso anônimo. Nenhum desses ensaios equivale a autenticação remota ou homologação Quest 2.
- **Vercel.** Último estado observado: equipe `pyedros-projects` acessível, sem projeto SAFEVISION identificado. Plano e disponibilidade de prévia gratuita aguardam confirmação. Nenhum deploy da V1 ou URL HTTPS foi gerado. A publicação anterior da candidata C é independente.
- **Supabase.** Último estado observado: conector autenticado, sem ambiente SAFEVISION dedicado. A organização identificada tinha dois projetos ativos. Confirme destino, região e capacidade gratuita antes de provisionar. `supabase/migrations/20261121194021_platform_foundation.sql` não foi aplicada remotamente.

Primeira ação da próxima execução: verificar as confirmações da Vercel e do Supabase e reconfirmar os destinos. Validar a prévia da fundação em HTTPS antes de usar o dashboard com contas reais. Verificar os sete segmentos no servidor e a reconstrução no navegador. Depois aplicar a migração somente ao ambiente Supabase de desenvolvimento autorizado, validar Auth e RLS com duas contas e testar o dashboard conectado. O headset continua a cargo da homologação física. Siga o [protocolo de relatório](../AGENTS.md) a cada entrega.

## Retomada após a primeira prévia HTTPS

O ponto de retomada acima é histórico. A [Vercel Preview](https://safevision-platform-4y8u5a0md-pyedros-projects.vercel.app/) está `READY` no projeto existente, commit `593e343`. Dashboard, visualizador, navegação, cinco riscos e sete binários foram verificados em HTTPS. O GLB recompôs o SHA-256 original. Veja [evidência do navegador](qa-vercel-preview.json) e [registro de implantação](VERCEL_DEPLOYMENT.md).

A primeira ação agora é obter a autorização explícita para a migração no projeto `safevision3d` (`qltabckpluhxnskxgofx`, `us-east-1`), cuja branch principal é produção, ou seguir com um ambiente local isolado. A inspeção encontrou zero tabelas públicas, zero políticas públicas e zero migrações. Depois da autorização, aplicar somente a migração versionada, validar Auth/RLS com duas contas e configurar as variáveis públicas e redirecionamentos para a prévia. Não alterar a produção Vercel, a `main` ou `apps/viewer/`.

## Missão 06 — migração aplicada

O ponto anterior é histórico. Em 21/11/2026 a migração inicial foi aplicada uma única vez no `safevision3d` autorizado. O histórico remoto é `20261121204325`. Esta branch ajusta o nome do arquivo ao registro remoto, com o SQL e o SHA-256 preservados. Antes de qualquer comando de migração, confira se o checkout contém `supabase/migrations/20261121204325_platform_foundation.sql`. Não reaplique a versão histórica `20261121194021`.

Foram confirmadas as três tabelas, oito políticas e três gatilhos. A API anônima foi negada nas três tabelas. A validação Auth com duas contas reais ainda está pendente. Primeira ação da próxima execução: confirmar o escopo para configurar Auth e Vercel Preview e obter duas contas de teste autorizadas. A prévia atual da V1 segue disponível com a Clínica ÁUREA e sem backend configurado. Veja [a auditoria e o plano de integração](RELATORIO_MIGRACAO_SUPABASE_06.md).

## Missão 07 — preparação da integração

O [plano de Auth e Preview](PLANO_AUTH_PREVIEW_07.md) registra as aprovações específicas solicitadas, o alias exato, as duas URLs de retorno e o roteiro com dois usuários. O conector confirmou provedor de e-mail ativo, cadastro permitido e confirmação obrigatória. O navegador não tinha sessão administrativa Supabase. A lista de retornos, o Site URL, os templates, SMTP e limites continuam pendentes de inspeção autenticada.

A branch `integration/auth-preview-e2e` corrige o encaminhamento de recuperação sem verificador PKCE e expande o ensaio de Chrome com respostas simuladas. Ela desativa seu deploy automático para permitir revisão antes da aprovação. Primeira ação: confirmar as duas autorizações, abrir sessão administrativa Supabase para inspeção e combinar duas contas de teste controladas. A migração remota já existe e não deve ser reaplicada.

## Missão 08 — prévia conectada

As autorizações da Missão 08 substituíram o plano histórico da Missão 07. A [prévia HTTPS](https://safevision-platform-2bzty7au8-pyedros-projects.vercel.app/) está `READY` no deploy `dpl_Aq1pu45FoBBxKpAzLXvqZ71TqFza` do commit corrigido `6a2a926`. As duas variáveis do Supabase estão restritas a Preview e à branch `integration/auth-preview-e2e`. O código do visualizador e o histórico de migração permanecem iguais.

Primeiro passo: entrar no painel administrativo Supabase ou pedir ao responsável para confirmar que as duas URLs exatas do deploy canônico foram adicionadas. A seguir, usar duas caixas de teste controladas e o mesmo perfil de navegador por fluxo PKCE. A conexão pública de Auth foi confirmada. Cadastro, entrega de e-mail, sessão real, persistência e acesso cruzado entre usuários ainda não foram homologados. [Relatório e roteiro](RELATORIO_MISSAO_08.md)

## Missão 09 — Conta A confirmada

O responsável confirmou que os dois retornos exatos da prévia canônica permaneceram salvos e relatou o recebimento do e-mail de cadastro. A leitura agregada do Supabase encontrou uma conta com e-mail confirmado, nenhuma pendente e uma com registro de entrada. A captura do responsável mostra a sessão ativa e um projeto carregado na Visão geral. A primeira ação pendente é observar um login novo com senha e confirmar uma segunda caixa controlada pelo responsável. Use o [relatório da Missão 09](RELATORIO_MISSAO_09.md) para retomar recuperação, CRUD e RLS A/B.

## Missão 10 — Homologação parcial

A regressão da Clínica ÁUREA e a leitura anônima foram revalidadas na mesma prévia. A Conta A segue confirmada. O responsável informou que quer acesso público e ainda não tem uma segunda caixa de teste. O domínio oficial retorna 404 na raiz e em `/clinica/`. Retomar o novo login e a recuperação da Conta A com o titular, e tratar a publicação no domínio oficial em etapa autorizada. [Ponto de retomada da Missão 10](RELATORIO_MISSAO_10.md)

## Missão 11 — SAFEVISION Studio

O Studio está implementado na branch `feature/safevision-studio-demo`, derivada do PR #7. O módulo reconhece os dois PDFs oficiais da Etapa 6 em memória e abre o tour original com uma única instância. Próxima ação: revisão visual local pelo proprietário. As pendências de autenticação/RLS e a publicação no domínio oficial continuam em etapas separadas. [Guia](SAFEVISION_STUDIO.md) · [Validação](RELATORIO_STUDIO_DEMO.md)

## Missão 12 — Revisão visual local

A branch feature/platform-v1-premium-ui reúne o redesign das seis rotas sobre o PR #8. Chrome passou nas seis larguras, na regressão do Studio e no dashboard com API simulada. A próxima ação é a revisão visual pelo proprietário. [Relatório e capturas](RELATORIO_REDESIGN_12.md)

## Missão 13 — Inspeções e relatórios

Rascunhos locais por caso, acesso ao visualizador e relatório A4 foram testados sobre a base aprovada do PR #9. A proposta de persistência remota está em docs e aguarda revisão. [Relatório e evidências](RELATORIO_MISSAO_13.md)

## Missão 14 — Persistência híbrida

O modo local permanece ativo por padrão. Sincronização, resolução de conflitos e importação têm testes no Marco A. O relatório indica a origem da avaliação. Consulte os limites da validação e o plano para uma ativação autorizada. [Relatório da Missão 14](RELATORIO_MISSAO_14.md)

## Missão 15 — Contas e projetos

A branch feature/accounts-projects-v2 deriva do PR #11. Revise a carteira em loopback na porta 4181. O shell do tour é a primeira prioridade futura da M16. A M14B aguarda autorização independente. [Relatório](RELATORIO_MISSAO_15.md) · [QA](QA_MISSAO_15.md)
