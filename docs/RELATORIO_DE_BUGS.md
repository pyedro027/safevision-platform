# Registro de falhas da estabilização

13 de dezembro de 2026 · reprodução local em Chrome 159, base 8f58216. O navegador usou perfis descartáveis. Os ensaios de conta usaram o SDK real com uma API simulada. O ensaio documental usou os dois PDFs privados em loopback. Cada linha representa uma causa, inclusive quando causa mais de um sintoma.

| ID | Gravidade | Como reproduzir e impacto observado | Causa e correção aplicada | Regressão e resultado |
|---|---|---|---|---|
| Q01 | P0 | Em detalhes de um projeto privado, acionar “Ir para o conteúdo” pelo teclado. Sair em outra aba. Conteúdo privado permanecia desenhado. Acesso direto ao fragmento também podia travar. | O fragmento de foco substituía a rota e interrompia o render. O atalho agora leva o foco ao conteúdo sem mudar o endereço. O fragmento antigo é normalizado. | S · preservou a URL, moveu o foco, removeu o projeto após saída e recuperou o acesso direto. |
| Q02 | P1 | Em Conta, escolher Mostrar e errar a senha. O texto permanecia visível depois da rejeição. | A limpeza por tipo ignorava o campo exibido como texto. A busca agora usa o nome e redefine visibilidade e botão. | S · campo vazio e mascarado, botão desativado quanto à exibição e nova entrada válida. |
| Q03 | P0 | Abrir a mesma ficha em duas abas. Salvar na segunda e depois salvar ou limpar na primeira. A gravação antiga substituía a nova sem aviso. | Faltava conferir o conteúdo usado ao iniciar a edição. A ficha verifica a versão local antes de salvar ou limpar e orienta a copiar a edição conflitante. | I · salvar e limpar obsoletos bloqueados, conteúdo recente preservado. |
| Q04 | P1 | Bloquear o armazenamento do site e abrir as inspeções. O módulo podia parar durante a leitura. | O acesso ao armazenamento podia lançar uma exceção antes da proteção de leitura. Tratamento na abertura e retorno navegável. | I · bloqueio sinalizado e navegação mantida. |
| Q05 | P3 | Começar observação e recomendação com linha em branco, salvar e reabrir. A primeira quebra desaparecia. | O analisador HTML consome a quebra inicial de textarea. A aplicação preenche o valor após criar o controle. | I · os dois textos foram recuperados integralmente. |
| Q06 | P2 | Abrir ficha inédita. A interface indicava salvamento inexistente. | Ausência de registro confundida com registro persistido. Estado inicial explícito. | I · “Sem registro” em ficha nova. |
| Q07 | P1 | Reter a resposta da configuração na primeira página. A inicialização aguardava indefinidamente. | A busca inicial não tinha prazo. Limite de 15 s para configuração e limite próprio de 15 s para o SDK quando habilitado. | R · config_timeout e config_offline recuperam a interface. As suítes de conta exercitam o SDK com configuração. |
| Q08 | P1 | Abrir relatórios com a fonte de fichas sem responder. A tela continuava carregando. | Faltava limite para a leitura das fichas. Sinal de 20 s integrado ao tratamento de falhas. | R · cards_timeout encerrou a espera com mensagem. |
| Q09 | P1 | No Studio documental, solicitar arquivos-base e reter a resposta. O comando permanecia ocupado. | A leitura paralela dos PDFs não tinha cancelamento ou prazo. Controlador por operação e limite de 20 s com liberação do botão. | R · expired_document_request devolveu o controle. |
| Q10 | P2 | Iniciar a leitura automática, selecionar PDFs válidos manualmente e receber falha tardia da primeira leitura. O aviso antigo substituía o sucesso. | Só o sucesso confrontava a revisão. Cancelamento ao trocar seleção, iniciar o modelo ou sair e verificação da revisão também no erro. | R · late_error_does_not_override_selection manteve o resultado recente. |
| Q11 | P2 | Abrir a clínica em build visitante com cache frio. O navegador buscava SDK sem serviço configurado e PNG de 1.797.613 bytes. | Importação antecipada e imagem pesada. SDK local sob demanda e derivado WebP sem perda de 848.948 bytes, 1500 × 1000, RGB idêntico. O PNG de referência permanece no inventário. | R · lightweight_guest não requisitou os dois recursos antigos. As medidas quantitativas estão no comparativo. |

## Evidência e limites

- S usa `tests/session_navigation_browser.py` e o commit `769a9f0`.
- I usa `tests/inspection_concurrency_browser.py` e o commit `29b5e25`.
- R usa `tests/resilience_browser.py` e o commit `13b5e8f`. Na referência, cinco dos sete cenários falharam. A indisponibilidade imediata da configuração e o cancelamento do Studio já funcionavam. Na revisão os sete passaram. As esperas foram aceleradas no teste.
- Os dois P0 se referem ao impacto possível no navegador local. Q01 expunha dados já exibidos naquele perfil. O teste não demonstrou leitura do banco por outra conta. Q03 tem proteção otimista, sem transação entre a leitura e a escrita do armazenamento. Gravações exatamente simultâneas ainda merecem ensaio e não têm garantia de exclusão mútua.
- Total do produto de 11 falhas reproduzidas e tratadas, duas P0, cinco P1, três P2 e uma P3. Há também uma falha de infraestrutura de teste.

## T01 · P2 · Fila do servidor local de testes

No Windows, repetir a suíte IWER em Chrome com o servidor HTTP padrão do Python provocava esperas intermitentes pelos controles de VR. A execução instrumentada registrou conexão recusada para o carregador do Babylon e o tour na rota integrada. O servidor permanecia ativo e a fila padrão permitia apenas cinco conexões pendentes. O erro gráfico não foi demonstrado nesses episódios. Não há captura de rede das duas primeiras esperas que permita atribuí-las individualmente à mesma causa.

O commit `d36b5c2` usa uma fila de 64 no servidor de ensaio. Mantém os prazos, as asserções, os scripts publicados e o renderizador. A suíte completa passou três vezes seguidas após a mudança. A nova suíte de gatilho verificou a abertura da P11 e as dez seleções de estado. A evidência está em [Regressões](REGRESSION_TESTS.md).
