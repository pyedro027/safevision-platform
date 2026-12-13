# Desempenho da plataforma e da Clínica ÁUREA

Comparação local entre `8f58216` (antes) e `7ea1e60` (depois), com três execuções por revisão.

**As três telas transferiram menos dados em todas as repetições.** A redução foi de 59,5% no início, 53,7% na ÁUREA e 54,6% na conta. Cada tela solicitou um recurso a menos. A conta levou 10 ms a mais para abrir na mediana. A revisão passou a carregar o SDK do Supabase conforme a configuração e a usar uma imagem WebP da recepção na plataforma. O teste usou a configuração local sem contas.

**A entrada na recepção passou de 3,438 s para 3,094 s na mediana.** A transferência mediana dentro do visualizador permaneceu em 124.190.493 bytes. A taxa de quadros caiu de 49,97 para 47,27 FPS e o intervalo entre quadros aumentou nas três repetições. Vale repetir a medição de fluidez no equipamento de apresentação. A amostra curta não permite atribuir a queda a uma mudança específica.

## Condições e método

- Windows 11 Pro, compilação 26300, AMD Ryzen 5 2600 com 6 núcleos e 12 processadores lógicos, 16 GB de RAM e Radeon RX 580 2048SP instalada.
- Chrome 159.0.8154.59 sem interface gráfica, Playwright, área de 1280 × 720 e opção `--enable-unsafe-swiftshader`. A opção permite renderização por software. O teste não identificou qual renderizador o Chrome escolheu nem mediu o uso da GPU.
- Distribuições estáticas via HTTP em `127.0.0.1`, com `config.json` igual a `{}`. Sem simulação de latência ou limitação de CPU. O roteiro limpa o cache HTTP do navegador antes de cada uma das três telas. A entrada no 3D parte de `#conta`, na mesma página e sem nova limpeza. O cache do sistema operacional pôde ser reutilizado.
- O [roteiro de medição](../tests/stability_browser.py) da revisão `7ea1e60` executa um ciclo por amostra com `--seconds 0`. Para reproduzir, configure `CHROME_PATH` com o executável do Chrome e rode `python tests/stability_browser.py <pasta-da-distribuicao> <saida.json> --seconds 0` três vezes para cada distribuição, com saídas distintas.
- As colunas seguem a ordem de `base1.json` a `base3.json` e de `final1.json` a `final3.json`. Cada linha tem sua própria mediana. A variação usa `100 × (mediana depois / mediana antes − 1)` antes do arredondamento. O traço indica base zero. As seis execuções registraram zero erros de página ou console, zero respostas HTTP com status a partir de 400 e zero solicitações com falha.

## Telas com cache HTTP limpo

O tempo vai do início da navegação até o teste confirmar o primeiro título visível e concluir a decodificação das imagens. Inclui a espera da automação. As solicitações correspondem às entradas de recurso de Resource Timing e os bytes à soma de `transferSize`. A contagem exclui o documento principal e pode incluir recursos atendidos pelo cache. O observador de tarefas longas registra as durações em milissegundos inteiros.

| Indicador | Antes 1 / 2 / 3 | Mediana antes | Depois 1 / 2 / 3 | Mediana depois | Variação |
|---|---:|---:|---:|---:|---:|
| `#inicio` tempo (ms) | 246 / 210 / 221 | 221 | 216 / 210 / 211 | 211 | −4,5% |
| `#inicio` solicitações | 22 / 22 / 22 | 22 | 21 / 21 / 21 | 21 | −4,5% |
| `#inicio` transferência (B) | 370.017 / 370.017 / 370.017 | 370.017 | 149.763 / 149.763 / 149.763 | 149.763 | −59,5% |
| `#inicio` tarefas longas | 1 / 1 / 1 | 1 | 1 / 1 / 1 | 1 | 0% |
| `#inicio` total em tarefas longas (ms) | 56 / 55 / 54 | 55 | 54 / 50 / 51 | 51 | −7,3% |
| `#aurea` tempo (ms) | 199 / 238 / 142 | 199 | 144 / 163 / 154 | 154 | −22,6% |
| `#aurea` solicitações | 26 / 26 / 26 | 26 | 25 / 25 / 25 | 25 | −3,8% |
| `#aurea` transferência (B) | 2.175.866 / 2.175.866 / 2.175.866 | 2.175.866 | 1.006.947 / 1.006.947 / 1.006.947 | 1.006.947 | −53,7% |
| `#aurea` tarefas longas | 0 / 0 / 0 | 0 | 0 / 0 / 0 | 0 | — |
| `#aurea` total em tarefas longas (ms) | 0 / 0 / 0 | 0 | 0 / 0 / 0 | 0 | — |
| `#conta` tempo (ms) | 135 / 109 / 138 | 135 | 145 / 131 / 160 | 145 | +7,4% |
| `#conta` solicitações | 21 / 21 / 21 | 21 | 20 / 20 / 20 | 20 | −4,8% |
| `#conta` transferência (B) | 2.141.076 / 2.141.076 / 2.141.076 | 2.141.076 | 972.157 / 972.157 / 972.157 | 972.157 | −54,6% |
| `#conta` tarefas longas | 0 / 0 / 0 | 0 | 0 / 0 / 0 | 0 | — |
| `#conta` total em tarefas longas (ms) | 0 / 0 / 0 | 0 | 0 / 0 / 0 | 0 | — |

## Entrada e renderização em modo tela

O cronômetro de entrada começa ao navegar para `#explorar?de=inicio`, inclui selecionar o modo tela e iniciar a visita, e termina ao identificar a recepção. O tempo interno `loadMs` abrange a leitura dos dados, a validação e importação do modelo e a preparação da cena. Esse tempo já compõe a entrada.

Os seis registros indicam Babylon.js 9.30.0, perfil `balanced`, 407 malhas ativas, 407 chamadas de desenho por quadro, 2.384.959 vértices, 45 materiais e 8 texturas. O teste observa por quatro segundos os eventos de fim de renderização na recepção, sem deslocamento. Calcula FPS entre o primeiro e o último evento e extrai os intervalos mediano e p95 por execução. Os recursos e as tarefas longas do iframe incluem também a fase de carregamento.

| Indicador | Antes 1 / 2 / 3 | Mediana antes | Depois 1 / 2 / 3 | Mediana depois | Variação |
|---|---:|---:|---:|---:|---:|
| Entrada na recepção (s) | 3,438 / 3,141 / 3,829 | 3,438 | 3,375 / 3,094 / 2,937 | 3,094 | −10,0% |
| Carga interna do modelo (ms) | 1.246,0 / 1.097,7 / 1.243,5 | 1.243,5 | 1.126,0 / 1.181,3 / 986,2 | 1.126,0 | −9,4% |
| Solicitações no iframe | 34 / 34 / 33 | 34 | 33 / 34 / 33 | 33 | −2,9% |
| Transferência no iframe (B) | 124.190.493 / 124.190.493 / 124.190.493 | 124.190.493 | 124.190.493 / 125.988.406 / 124.190.493 | 124.190.493 | 0% |
| Quadros renderizados | 193 / 192 / 192 | 192 | 182 / 183 / 183 | 183 | −4,7% |
| Quadros por segundo (FPS) | 49,97 / 49,43 / 50,14 | 49,97 | 47,34 / 46,93 / 47,27 | 47,27 | −5,4% |
| Intervalo mediano por quadro (ms) | 20,0 / 19,9 / 20,0 | 20,0 | 21,1 / 21,2 / 21,2 | 21,2 | +6,0% |
| Percentil 95 do intervalo (ms) | 21,0 / 21,8 / 21,7 | 21,7 | 22,5 / 22,6 / 22,4 | 22,5 | +3,7% |
| Tarefas longas no iframe | 8 / 8 / 7 | 8 | 7 / 7 / 8 | 7 | −12,5% |
| Total em tarefas longas (ms) | 1.847 / 1.674 / 1.958 | 1.847 | 1.880 / 1.424 / 1.546 | 1.546 | −16,3% |
| Maior tarefa longa (ms) | 713 / 732 / 850 | 732 | 687 / 577 / 530 | 577 | −21,2% |

Na segunda execução final o iframe transferiu 1.797.913 bytes acima da mediana. O registro agregado não identifica qual recurso explica a diferença. Os resultados de tela local não permitem prever o desempenho em HTTPS externo ou em WebXR no Quest 2.

## CPU, memória e encerramento da cena

Após voltar, o teste confirma a remoção do iframe, passa por Studio, inspeções, relatórios, projetos e apresentação e termina na ÁUREA. O Chrome fornece duas leituras, uma antes e outra após a coleta de lixo forçada (GC). A duração do ciclo vai da entrada na exploração até essa coleta. O contador `TaskDuration` acumula o tempo em tarefas da página desde a ativação das métricas, inclusive as telas anteriores ao ciclo. O teste não mediu o percentual de CPU da máquina ou do processo.

| Indicador | Antes 1 / 2 / 3 | Mediana antes | Depois 1 / 2 / 3 | Mediana depois | Variação |
|---|---:|---:|---:|---:|---:|
| Duração do ciclo (s) | 7,66 / 7,34 / 8,09 | 7,66 | 7,59 / 7,34 / 7,14 | 7,34 | −4,2% |
| `TaskDuration` antes do GC (s) | 4,333 / 4,138 / 5,001 | 4,333 | 4,220 / 3,862 / 3,707 | 3,862 | −10,9% |
| `TaskDuration` após GC (s) | 4,371 / 4,179 / 5,057 | 4,371 | 4,267 / 3,921 / 3,746 | 3,921 | −10,3% |
| Heap JS usado (B) antes do GC | 59.378.896 / 51.035.692 / 51.234.276 | 51.234.276 | 51.076.788 / 50.496.916 / 50.575.644 | 50.575.644 | −1,3% |
| Heap JS total (B) antes do GC | 122.617.856 / 121.831.424 / 122.617.856 | 122.617.856 | 121.831.424 / 122.355.712 / 121.044.992 | 121.831.424 | −0,6% |
| Nós DOM antes do GC | 1.662 / 1.662 / 1.662 | 1.662 | 1.656 / 1.660 / 1.455 | 1.656 | −0,4% |
| Ouvintes JS antes do GC | 199 / 199 / 199 | 199 | 199 / 199 / 198 | 199 | 0% |
| Documentos antes do GC | 4 / 4 / 4 | 4 | 4 / 4 / 4 | 4 | 0% |
| Frames de documento antes do GC | 4 / 4 / 4 | 4 | 4 / 4 / 4 | 4 | 0% |
| Heap JS usado (B) após GC | 3.212.004 / 3.212.004 / 3.211.844 | 3.212.004 | 3.023.636 / 3.023.692 / 2.783.528 | 3.023.636 | −5,9% |
| Heap JS total (B) após GC | 5.906.432 / 5.120.000 / 5.382.144 | 5.382.144 | 5.644.288 / 5.906.432 / 5.906.432 | 5.906.432 | +9,7% |
| Nós DOM após GC | 239 / 239 / 239 | 239 | 237 / 237 / 237 | 237 | −0,8% |
| Ouvintes JS após GC | 35 / 35 / 35 | 35 | 35 / 35 / 35 | 35 | 0% |
| Documentos após GC | 3 / 3 / 3 | 3 | 3 / 3 / 3 | 3 | 0% |
| Frames de documento após GC | 3 / 3 / 3 | 3 | 3 / 3 / 3 | 3 | 0% |

O heap JavaScript usado após a coleta caiu 5,9% na mediana e a capacidade total do heap aumentou 9,7%. São leituras após a saída do 3D. Elas não medem o pico de memória da cena, a RAM total do navegador ou a memória de vídeo. Os frames de documento do Chrome são contextos de navegação, distintos dos quadros renderizados. Um ciclo por execução é insuficiente para descartar vazamentos ao longo de uma sessão.

## Sessão de estabilidade

O ensaio contínuo da candidata durou 600,55 segundos, em 38 ciclos de entrada e saída, incluindo seleção de quatro ambientes, operação da P11, cinco fichas em dois estados e retorno pelo Studio, inspeções, relatórios, projetos, apresentação e clínica. Houve sobreposição com outros testes de navegador em parte da sessão. A consulta dos módulos foi feita em modo visitante. Os ensaios de edição e impressão foram separados.

| Leitura após coleta forçada | Primeiro ciclo | Último ciclo | Máximo |
|---|---:|---:|---:|
| Heap JS em bytes | 3.048.508 | 3.408.456 | 3.412.196 |
| Nós DOM | 237 | 237 | 237 |
| Ouvintes | 35 | 35 | 35 |
| Documentos / frames | 3 / 3 | 3 / 3 | 3 / 3 |

A mediana dos FPS das janelas de quatro segundos ficou em 50,04. Os primeiros cinco ciclos deram 49,00 e os últimos cinco, 50,04. O heap usado cresceu 359.948 bytes entre as extremidades e oscilou próximo de 3,4 MB na parte final. O teste não capturou falhas de rede, erros de página ou console. Sem tendência crescente na contagem de ouvintes ou nós após a coleta. O controlador da cena desconecta o observador, cancela o relógio, interrompe os ouvintes e remove o iframe. O Studio também cancela leituras pendentes ao sair. Não houve recenseamento nativo de buffers, workers, URLs temporárias ou contextos GPU. A coleta forçada altera a pressão de memória. Ensaios de 30 e 60 minutos não foram executados.
