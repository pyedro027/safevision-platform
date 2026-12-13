# SAFEVISION Platform · Auditoria final e decisão de entrega

13 de dezembro de 2026 · [PR #16 em rascunho](https://github.com/pyedro027/safevision-platform/pull/16) · **Candidata para homologação controlada. Produção preservada.**

| Indicador | Resultado |
|---|---|
| Defeitos reproduzidos e corrigidos | 11 da aplicação e 1 do ambiente de ensaio |
| Suítes distintas | 19 executadas, 19 com resultado final positivo, 0 com falha final |
| Pendências agrupadas para decisão | 6, descritas em N |
| Alterações da branch sobre 8f58216 | 20 arquivos em 6 commits incluindo este registro |
| Originais | 42 verificados, sete segmentos, SHA-256 integral preservado |

## A. Estado inicial

O checkout de recuperação estava limpo em `8f58216efa870b047b2813ef478bfde40c8e9c19`. A branch de manutenção foi criada nesse ponto em outra árvore de trabalho. Foram identificadas 16 branches remotas na partida, com os PRs #1 a #3 fechados e #4 a #15 em aberto. A produção usava a main `0084398b4f55948d2c731c2eb88fd7fc57eebc22`. O PR #16 compara apenas as correções adicionais com `hotfix/quest2-render-pipeline-v2`. Ele não integra por si só a cadeia anterior na main.

### Arquitetura que foi verificada

| Camada | Responsabilidades e fronteira |
|---|---|
| Aplicação estática | index.html e platform.js organizam as rotas por fragmento e o ciclo de sessão. workspace.js apresenta início, clínica e configurações. presentation.js conduz o guia. |
| Contas e projetos | Conta, projetos e detalhe por identificador. SDK local do Supabase, PKCE, project-data.js e projects.js. Listagem paginada, filtros por proprietário, edição e exclusão condicionadas à versão lida, histórico separado. |
| Documentos e Studio | studio/demo-files.js compara nome, extensão, tamanho, assinatura e digest. studio.js controla seleção, demonstração, importação local e descarte. As pranchas acionam uma demonstração preexistente. Não há conversão universal nem envio de arquivos ao servidor nesse fluxo. |
| Clínica e Quest | exploration.js e studio/clinic-session.js verificam o manifesto e gerenciam o iframe. A ponte confere origem e janela remetente. A edição integrada, a entrada histórica e a rota XR dedicada têm ciclos próprios. O build copia a origem protegida e gera as entradas derivadas. |
| Inspeções | inspection.js, inspection-store.js e inspection-sync.js separam formulários, relatórios, armazenamento por identidade/modelo/código e adaptador de sincronização. Rascunhos no navegador podem ser lidos por quem controla aquele perfil. Não há garantia de backup remoto. |
| Distribuição | scripts/build-platform.mjs, scripts/build-quest.mjs e vercel.json. Cópias de dependências e arquivos da clínica são conferidos no build. Configuração de contas é opcional. A variável de PDFs fica somente no ensaio autorizado. |

A revisão manteve as três entradas do visualizador e os recursos originais usados em diferentes builds. A repetição tem finalidade de comparação e recuperação. As suítes carregaram os módulos exercitados sem importações ausentes no resultado final. Não se removeu código por heurística de desuso.

## B. Bugs encontrados

O [registro de defeitos](RELATORIO_DE_BUGS.md) discrimina as 11 causas de produto e uma de teste. As mais sensíveis deixavam um projeto antigo visível após sair de outra aba e permitiam sobrescrever alterações locais com uma ficha desatualizada.

## C. Bugs corrigidos

- `769a9f0` preserva a rota ao navegar por teclado, limpa o conteúdo após a saída e redefine a senha exibida.
- `29b5e25` verifica versões locais antes de gravar ou limpar, trata armazenamento inacessível e preserva o conteúdo dos campos e o estado inicial correto.
- `13b5e8f` limita esperas na configuração, fichas e PDFs, descarta resultados obsoletos e reduz transferência.
- `7ea1e60` acrescenta a matriz de navegação e as medições de estabilidade.
- `d36b5c2` amplia a fila do servidor HTTP dos testes e cobre gatilho, porta e menu em IWER.
- O sexto commit consolida quatro relatórios e a continuidade. Os dois últimos commits não alteram o aplicativo distribuído.

## D. Segurança e procedência

Em leitura do catálogo, os privilégios e as políticas indicam isolamento por identidade. A aplicação usa filtros do cliente Supabase e identificadores validados. Foram revistos escape de dados em HTML, mensagens por texto, callbacks de conta, campos, origens da ponte e seleção local de arquivos. A revisão não encontrou chave administrativa no código alterado ou na configuração pública inspecionada. Não houve teste invasivo. O alerta de [proteção de senhas vazadas](https://supabase.com/docs/guides/auth/password-security#password-strength-and-leaked-password-protection) continua aberto no serviço. Nenhuma configuração administrativa foi modificada.

A consulta ao [OSV](https://osv.dev/) retornou zero registros para as nove combinações de pacotes e versões examinadas, incluindo Babylon.js e dependências Supabase. Isso não certifica artefatos personalizados. O carregador Babylon 9.30.0 e o SDK Supabase 2.119.2 coincidiram com os pacotes confrontados. O núcleo preservado de Babylon 9.30.0 tem 8.620.599 bytes, SHA-256 `e9b1eb08b4efbcfb4206847e47d2cc33074e498760bdaf5a0447090b7c4772fc`, coerente com o inventário do projeto. A distribuição comparada de npm e [CDN](https://cdn.babylonjs.com/v9.30.0/babylon.js) tem 8.619.713 bytes e SHA-256 `ff331103574d58a94e68353087721260628a4a6dd5521aa98949127bde73bbff`. A origem da diferença permanece indeterminada. O arquivo foi preservado.

## E. Correções de segurança

Eliminadas duas formas de exposição visual, a credencial que continuava visível depois de erro e o projeto que permanecia em tela. Preservados PKCE, RLS, confirmação de e-mail e controles de acesso Vercel. A comparação local de revisões reduz perda de trabalho entre abas, sem garantir atomicidade de gravações simultâneas.

## F. Otimizações

O WebP sem perda usado pela interface preserva os pixels RGB da imagem da recepção. O SDK só é solicitado quando há configuração de contas. A leitura dos documentos agora é cancelada na troca de seleção ou saída. A versão 3D, seus recursos, as texturas, a iluminação e os perfis gráficos permanecem idênticos.

## G. Desempenho

[Condições e resultados completos](PERFORMANCE_FINAL.md). Em Chrome local no modo visitante, mediana de três execuções por revisão.

| Indicador | Antes | Depois |
|---|---:|---:|
| Início | 221 ms | 211 ms |
| Clínica, página de entrada | 199 ms | 154 ms |
| Conta | 135 ms | 145 ms |
| Transferência da página da clínica | 2.175.866 B | 1.006.947 B |
| Entrada no 3D | 3,438 s | 3,094 s |
| FPS na recepção | 49,97 | 47,27 |
| Intervalo p95 | 21,7 ms | 22,5 ms |

A diferença de FPS exige nova medição no equipamento de apresentação. Não se demonstrou ganho geral de fluidez. O modelo continua sendo o custo dominante. A sessão de 600,55 s manteve contagens de nós e ouvintes estáveis, com aumento líquido do heap JS após coleta de 359.948 bytes. Não houve erro de console ou rede nesses 38 ciclos.

## H. Testes executados

[19 suítes, comandos e cobertura](REGRESSION_TESTS.md). A leitura do serviço remoto foi separada dos testes de escrita em ambiente descartável. Chrome público em perfil visitante abriu nove rotas, incluindo o formulário de entrada, sem erro nessa passagem. Chrome e Edge locais cobriram 90 combinações de rota, navegador e resolução, além da recarga.

## I. Regressões e falhas intermediárias

Cinco de sete cenários de resiliência falharam na base e passaram na correção. A falha intermitente do servidor de ensaio XR foi investigada. Antes do ajuste ocorreram três tentativas sem sucesso e uma completa. As três execuções posteriores passaram sem modificar prazos, asserções ou o cliente XR. Nenhuma suíte terminou reprovada na configuração final. A piora amostral em FPS e no tempo da tela de conta permanece explícita.

## J. Integridade da V03

GLB 2.0 de 113.018.368 bytes, SHA-256 `911f6af402a19aca8b6825ab6df840b56d3100089cbb69e4c0d4a705588402f0`. As sete partes remontadas e os 42 arquivos originais coincidiram com a referência. O GLB reúne 57 nós e 57 malhas, 525 primitivas, 43 materiais, duas texturas, 2.377.764 vértices e 2.330.138 triângulos incluindo alternativas. Nenhum compartilhamento de malha entre nós foi identificado. A contagem da cena em execução inclui objetos auxiliares.

As cinco fichas tiveram 21 campos conferidos por caso, sem divergência na comparação. Dez âncoras e cinco pares de geometria distintos. Ações de inspeção, alternância e retorno verificadas. Sem nova interpretação normativa ou declaração de conformidade.

| Caso | Evidência localizada | Estados |
|---|---|---|
| R01 | C03, limite de A12 e passagem P10 entre C01 e C04 | Circulação e dimensionamento, ambos |
| R02 | Extremidade leste de C01, vestíbulo P02-I/P02-E | Arranjo de portas sucessivas, ambos |
| R03 | A04, sanitário acessível proposto | Lavatório junto à transferência, ambos |
| R04 | A08, J01 e DEF_EST_P01 | Esquadria e pilar, ambos |
| R05 | A09, F009 e BASE_EST_V01 | Ramal e viga, ambos |

## K. Realidade virtual

A [Recovery física informada pelo proprietário](https://safevision-quest2-recovery.vercel.app/vr/index.html) mantém o commit `06fda25` e o deployment `dpl_6gvSCv5XQhCVFwQ8BrFi2umuTL6C`. Resposta HTTPS 200 e política de rastreamento restrita à própria origem. O ensaio histórico `3836a7c` com tela preta não deve ser usado para demonstração. A rota integrada legada ainda pode interromper quadros sob suspensão simulada. Usar a entrada dedicada para a validação física. No IWER foram observadas câmeras por olho, movimento efetivo, giro, grip, gatilho, porta, casos, falhas de sessão, saída e reentrada. A imagem do visor da candidata ainda precisa ser verificada no equipamento.

## L. Banco e autenticação

Supabase safevision3d em us-east-1, PostgreSQL 17.12.0.000, estado ACTIVE_HEALTHY na leitura. Catálogo público com três chaves primárias, três estrangeiras validadas, quatro restrições de verificação e três gatilhos. RLS ativa em profiles (3 políticas e 1 índice), projects (4 e 2) e project_versions (1 e 2). Sem privilégios anônimos de escrita ou leitura nessas tabelas. Dois índices com aviso de pouco uso foram mantidos. Migração 20261121204325 aplicada. A migração 20261122003740 de inspeções permanece local e a sincronização está desligada. Não foram criadas contas, alteradas linhas ou aplicadas migrações remotas.

Cadastro por e-mail habilitado com confirmação, entrada anônima desabilitada. A API disponível não expôs Site URL, redirects atuais e SMTP para conferência integral. Cadastro, recuperação e sessão foram exercitados com SDK real e serviço simulado. Isolamento exercitado em PostgreSQL local. Nenhum envio real de e-mail ou renovação remota de token foi certificado.

## M. Publicação e reversibilidade

- [Produção](https://safevision-platform.vercel.app/) em `0084398`. O alias resolveu inicialmente para `dpl_GMNshJsxQSfVrfuXHdneEgMui9RC`. Outra implantação listada da mesma revisão era `dpl_7sEMjVXty8oTsmyKwoSM4YqAoFT7`. Foram listadas sete implantações anteriores da plataforma. Nenhum alias alterado manualmente. O serviço hospedado funciona sem servidor local.
- HTTPS público com HSTS e revalidação. Página, configuração, Studio e entrada histórica da clínica retornaram 200. Os dois PDFs e /vr/index.html retornaram 404 no domínio de produção. O XR publicado tem domínio próprio. Os PDFs são optativos, ausentes do build público e da prévia. Não há autorização presumida de publicação.
- [Prévia do código](https://safevision-platform-eyxmdtqvo-pyedros-projects.vercel.app/) em `7ea1e6067f0f5cda558a72e0b68c3056e41d6247`, deployment `dpl_AUgAooPTUfccxibvhWD6GJyQnQ2U`, alvo Preview e build READY. O log registrou a conclusão da cópia e validação pelo inventário. Acesso autenticado pelo conector Vercel. Respostas 200 para entrada, configuração vazia, plataforma, inspeção, Studio, rota XR e manifesto com hash correto. ETags dos quatro arquivos textuais da interface correspondem aos objetos Git. O recurso de listagem da árvore Vercel devolveu 404. A verificação remota usou logs, respostas e manifesto. A remontagem binária foi feita localmente. A prévia requer acesso Vercel e não oferece login Supabase.
- Para retirar a candidata, manter os aliases atuais e o PR sem merge. Para reproduzir o estado anterior, criar árvore separada em `8f58216` e usar o build isolado. Evitar executar o build em pasta de trabalho com distribuição particular existente. Se houver promoção futura com incidente, selecionar apenas a implantação anterior identificada e obter aprovação antes de trocar o alias. Não apagar versões ou reverter banco.

## N. Seis pendências para decisão

1. Conferir Site URL, redirecionamentos, SMTP, entrega de e-mail, renovação de sessão e isolamento remoto com duas identidades autorizadas em ambiente isolado.
2. Homologar a candidata no Quest 2, sentado, imagem nos dois olhos, giro, caminhada, grip, gatilho, P11, cinco casos, saída e reentrada. Manter a Recovery separada até aprovação.
3. Esclarecer a procedência da cópia histórica do Babylon antes de avaliar qualquer substituição.
4. Avaliar com o titular o alerta de senha vazada e as condições do plano, sem contratação automática.
5. Repetir desempenho com carga controlada, ensaios de 30 e 60 minutos, GPU real, Firefox, Safari, dispositivos físicos e acessibilidade ampliada. Incluir concorrência simultânea de abas.
6. Manter os PDFs de uso local até decisão expressa de divulgação. Validar o leitor e o zoom nativos nos navegadores de destino.

## O. Candidata

[Entrada da candidata protegida](https://safevision-platform-eyxmdtqvo-pyedros-projects.vercel.app/) · [Rota VR dedicada da candidata](https://safevision-platform-eyxmdtqvo-pyedros-projects.vercel.app/vr/index.html) · [PR para revisão](https://github.com/pyedro027/safevision-platform/pull/16). A autorização final de publicação permanece necessária.

## Critérios de aceite

| Nº | Requisito | Situação | Evidência ou limite |
|---|---|---|---|
| 01 | Build | APROVADO | Build local e prévia READY |
| 02 | Acesso | APROVADO | Público existente e prévia protegida conferidos |
| 03 | Navegação | CORRIGIDO E VALIDADO | Q01 e matriz com recarga |
| 04 | Críticos conhecidos sem mitigação | PARCIALMENTE VALIDADO | Q01 e Q03 mitigados. Limite atômico local e entrada XR legada |
| 05 | Exceções recorrentes nos fluxos testados | CORRIGIDO E VALIDADO | Q04, matriz e sessão longa |
| 06 | Dashboard | CORRIGIDO E VALIDADO | Q07 e navegação |
| 07 | Autenticação | PARCIALMENTE VALIDADO | SDK e simulação, sem ciclo remoto completo |
| 08 | Projetos privados | PARCIALMENTE VALIDADO | PGlite e catálogo, sem duas contas reais |
| 09 | Clínica | APROVADO | Modelo, modos, setores e retorno |
| 10 | Original | APROVADO | Manifesto e GLB |
| 11 | Navegação 3D | APROVADO | 38 ciclos no navegador |
| 12 | Portas e colisões | PARCIALMENTE VALIDADO | 24 folhas, P11 e F060. Percursos não exaustivos |
| 13 | Casos | APROVADO | Dez estados, fichas e gatilho |
| 14 | Studio | CORRIGIDO E VALIDADO | Q09 e Q10 com dois arquivos locais |
| 15 | Arquivos-base autorizados | APROVADO | Build documental local |
| 16 | Inspeções | CORRIGIDO E VALIDADO | Q03 a Q06 em armazenamento local |
| 17 | Relatórios | CORRIGIDO E VALIDADO | Q08 e impressão A4 |
| 18 | Legibilidade de PDFs | PARCIALMENTE VALIDADO | Amostras de cotas e relatórios, leitor nativo pendente |
| 19 | Apresentação | APROVADO | Dez etapas |
| 20 | Responsividade | PARCIALMENTE VALIDADO | Chrome e Edge, dimensões simuladas |
| 21 | Estáticos | PARCIALMENTE VALIDADO | Inventário de build e amostra HTTPS, sem novo download remoto integral |
| 22 | Memória | PARCIALMENTE VALIDADO | Dez minutos, sem perfil GPU ou ensaios maiores |
| 23 | Gargalos | PARCIALMENTE VALIDADO | Menor transferência. FPS de amostra inferior |
| 24 | Segurança | PARCIALMENTE VALIDADO | Revisão defensiva e pendências D |
| 25 | RLS preservada | APROVADO | Catálogo de leitura e teste local, nenhuma migração remota |
| 26 | Credenciais | PARCIALMENTE VALIDADO | Q02, inspeção de configuração e diff. Sem certificação de histórico completo |
| 27 | WebXR | PENDENTE DE HOMOLOGAÇÃO | Emulado e Recovery preservada. Falta a candidata física |
| 28 | Regressões | CORRIGIDO E VALIDADO | 19 de 19 no resultado final |
| 29 | Recuperação disponível | APROVADO | Alias dedicado retornou 200 |
| 30 | Documentação | APROVADO | Relatório, registro, performance, testes e continuidade |
