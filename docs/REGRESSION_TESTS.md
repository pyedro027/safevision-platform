# Regressão da candidata de estabilização

13 de dezembro de 2026 · Windows 11 · Python e Playwright com Chrome 159.0.8154.59, Edge 159.0.4402.55 e Node 24.24.0. Todas as páginas automatizadas usaram perfis de teste. As verificações públicas foram somente de leitura.

## Contagem reproduzível

Uma suíte equivale a um script executável em `tests/`. Excluem-se os dois módulos auxiliares de fixtures. Há 19 suítes distintas, todas com resultado final positivo, sem contar repetições, carregamentos individuais e verificações complementares como suítes novas. O histórico inclui falhas antes das correções e três tentativas XR sem sucesso antes do ajuste do servidor.

| # | Script | Evidência da última execução válida | Resultado |
|---|---|---|---|
| 1 | integridade.py | 42 originais, sete partes e SHA-256 integral | Passou |
| 2 | motor.mjs | Seis cenários de eixos, zona morta, limites, tempo e colisor F060 | Passou |
| 3 | rls.mjs | PGlite com proprietário, segunda identidade, anônimo, CRUD e histórico | Passou |
| 4 | inspection_sync.mjs | Revisão condicional, privilégios, isolamento e adaptador HTTP simulado | Passou |
| 5 | platform_browser.py | SDK, PKCE de cadastro e recuperação, credenciais inválidas, sessão, perfil e CRUD com API simulada | Passou |
| 6 | accounts_projects_browser.py | 30 estados, seis larguras, teclado, expiração, falhas 401/403/404/429/500/503, busca, ordenação, edição, confirmação e histórico | Passou |
| 7 | session_navigation_browser.py | Limpeza da senha exibida, foco, URL, detalhe e saída em segunda aba | Passou |
| 8 | inspection_concurrency_browser.py | Estado vazio, quebra inicial, salvamento e limpeza obsoletos, armazenamento negado | Passou |
| 9 | resilience_browser.py | Sete casos de rede, seleção concorrente, cancelamento e transferência em modo visitante | Passou |
| 10 | inspection_browser.py | Cinco casos, dois avaliados, retorno, impressão com seis folhas A4 e recuperação de armazenamento inválido | Passou |
| 11 | redesign_browser.py | Seis rotas por seis larguras, teclado e foco | Passou |
| 12 | studio_browser.py | Arquivos do conjunto oficial por seleção e arraste, extensão, tamanho, conteúdo alterado, recuperação e repetição com cena única. Apenas GET da mesma origem | Passou |
| 13 | base_documents_browser.py | Dois downloads e hashes, visualização em iframe, foco, retorno ao modelo e uso no Studio local | Passou |
| 14 | presentation_browser.py | Dez etapas, visitante e sessão simulada, identificação privada mascarada, recarga, retomada e zero gravações pelo guia | Passou |
| 15 | unified_viewer_browser.py | Sete partes, menu com 21 setores, cinco pares de estados, sete resoluções, tela cheia, captura do ponteiro, rascunho e nova tentativa | Passou |
| 16 | navigation_matrix.py | Nove rotas × cinco tamanhos × dois navegadores, acesso direto e recarga. Voltar, avançar, trocas rápidas, perda de contexto sintética e nova carga em Chrome | Passou |
| 17 | stability_browser.py | Três amostras por referência e 38 ciclos completos em uma sessão de 600,55 s | Passou |
| 18 | quest_browser.py | Meta IWER, três sessões por execução, recuperação de recusa e interrupção, tela sem XR e cubos nos dois perfis. Três execuções completas consecutivas após T01 | Passou |
| 19 | quest_interactions.py | Observador simulado colocado junto à P11. Gatilho abre a folha, grip abre menu e raio do controle seleciona R01 a R05, proposta e problema | Passou |

### Histórico que importa para a repetição

A execução inicial da suíte 18 excedeu 150 s em cubos. A segunda passou. A terceira excedeu 45 s em Preparar VR e a quarta, instrumentada, registrou `ERR_CONNECTION_REFUSED` para o carregador e o tour em loopback. A fila HTTP de teste passou de 5 a 64 e as execuções 5, 6 e 7 terminaram com código zero. Durante 650 ms de suspensão artificial registraram 66, 66 e 65 quadros na entrada Recovery. Nas rotas legadas de controle, zero. Esta diferença é reproduzível e justifica manter a entrada dedicada. Contar quadros não comprova imagem mostrada no visor.

A primeira automação da perda de contexto perdeu o próprio iframe no retorno do comando. Agendar o evento antes de aguardar o estado de erro permitiu observar a desmontagem, acionar a nova tentativa e verificar o botão do modelo pronto. Nenhuma exceção de produto foi descartada. A execução preliminar de estabilidade foi interrompida com aproximadamente 200 s. A medição publicada é uma única sessão subsequente de 600,55 s, sem somar tempos.

### Verificações adicionais

- Abertura e fechamento programáticos no motor local em PROB e CORR. Foram acionadas 22 folhas por estado e 24 distintas, com deslocamento e retorno da matriz dos colisores. As 295 caixas incluem 270 colisores do inventário, 24 folhas e piso. Não houve divergência de habilitação. A operação utilizou uma posição livre da área de giro. Não equivale a percorrer a pé todas as combinações de rotas.
- A matriz cobriu 1920 × 1080, 1366 × 768, 1280 × 720, 768 × 1024 e 375 × 812, sem excesso de largura ou erros de página, console e HTTP. Inspeção visual amostral, incluindo tela pequena. A revisão de contraste da paleta sobre o fundo claro resultou em razões aproximadas de 13,22 para texto principal e 5,66 para texto secundário. Verificados foco, salto por teclado, retorno e mensagens. Contraste sobre todas as fotos, tecnologias assistivas e conformidade integral continuam sem certificação.
- As pranchas derivadas da V03 são documentação acadêmica. Conferidos dois hashes do inventário da Etapa 6, três páginas de plantas mais uma de detalhe em A1 e rasterização ampliada de cotas do sanitário. O acesso a zoom nativo do leitor não foi exercitado em todos os navegadores. Impressão de relatório com seis páginas e ensaio com texto longo em oito páginas A4. Os PDFs e as capturas privadas ficaram fora do Git.
- Verificados 18 arquivos JS/MJS da aplicação, scripts e testes com `node --check` no recorte de código próprio da plataforma. Verificados também espaços com `git diff --check`, integridade e execução dos módulos. Não houve atualização em massa ou instalação de linter no projeto.

## Como repetir

Use um checkout isolado. O build recria a pasta gerada dist. Para o perfil visitante, rode `node scripts/build-platform.mjs` sem variáveis de contas ou de documentos. Use Node nos três MJS e informe como argumento de rls e inspection_sync o módulo local do PGlite. Os demais testes usam Python, Playwright e, na impressão, pypdf. Defina CHROME_PATH, EDGE_PATH, QA_OUT, M15_EVIDENCE e M16_EVIDENCE para ambientes locais e pastas de evidências fora do repositório. Para XR, informe SAFEVISION_IWER com o módulo Meta IWER e SAFEVISION_QUEST_QA com a saída privada.

Sirva a distribuição em loopback para inspection_browser e redesign_browser e passe a origem e uma pasta de saída. Em studio_browser use o diretório dos dois PDFs como primeiro argumento e a pasta de evidências como segundo. Informe o executável via `--chrome` nesses três roteiros. Em uma cópia local à parte, forneça SAFEVISION_DEMO_PDF_DIR ao build para base_documents_browser e informe esse dist documental a resilience_browser. Nunca inclua os PDFs na prévia sem autorização. Para o teste prolongado use `python tests/stability_browser.py dist saida.json --seconds 600` em perfil visitante. [Métricas e ressalvas](PERFORMANCE_FINAL.md).
