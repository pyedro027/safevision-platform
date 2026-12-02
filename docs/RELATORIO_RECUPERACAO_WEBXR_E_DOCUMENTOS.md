# SAFEVISION PLATFORM · Recuperação WebXR e arquivos-base

02/12/2026 · Clínica ÁUREA · Ensaio do Projeto Integrador de 09/12/2026

## A. Versões preservadas

| Versão | Evidência | Acesso |
|---|---|---|
| V03 do Sites | Proprietário confirmou imagem e rastreamento da cabeça no Quest 2. Analógicos e seleção seguem sem confirmação | [Referência V03](https://safevision-aurea-v03.sappy-bud-2810.chatgpt.site/) |
| Primeiro candidato | Commit `3836a7c`, PR #14. O proprietário reportou tela preta nos dois olhos em duas sessões, com 2.712 e 2.775 quadros registrados, rastreamento, controles conectados e sem evento de perda WebGL | [Teste anterior](https://safevision-quest2.vercel.app/vr/index.html) |
| Novo candidato | Commit publicado `06fda251e1ba29c9cc03ae538827164671eab5dc`, deploy `dpl_6gvSCv5XQhCVFwQ8BrFi2umuTL6C`, projeto isolado | [Recuperação Quest 2](https://safevision-quest2-recovery.vercel.app/vr/index.html) |
| Plataforma oficial | Base `0084398` em main | [SAFEVISION Platform](https://safevision-platform.vercel.app/) |

## B. Origem da V03 publicada

O HTML público referencia `app.js`, que abre `WEB/index.html` em iframe. Os arquivos públicos `app.js`, `WEB/tour.js`, `WEB/modules/bridge.js` e `WEB/vendor/babylon.js` coincidem byte a byte com `SOFTWARE_SAFEVISION_V03/PUBLICAR`, `HOMOLOGACAO_QUEST2_ETAPA7_20261116/01_IMPLANTACAO/dist` e `INTEGRACAO_CONTROLADA_ETAPA6_20261115/03_PACOTE_INTEGRADO_ISOLADO`. O HTML do tour e o módulo XR divergem nesses três arquivos locais. A comparação usa as cópias efetivamente servidas pelos endereços públicos para esses pontos. O pacote local `TOUR_SAFEVISION_V03/WEB` coincidiu apenas no Babylon entre os arquivos efetivamente comparados.

## C. Matriz diferencial

| Componente | V03 publicada | Candidato testado `3836a7c` | Experimento e interpretação |
|---|---|---|---|
| Motor | Babylon 9.30.0, WebGL, stencil na criação da Engine, canvas antialias | Mesmo binário Babylon, SHA-256 `e9b1eb08b4efbcfb4206847e47d2cc33074e498760bdaF5a0447090b7c4772fc`; recuperação do contexto reativada na derivação | Motor e arquivos protegidos preservados. A versão do motor por si só não diferencia os casos |
| Entrada e espaço | `createDefaultXRExperienceAsync`, gesto no iframe, `immersive-vr`, `local-floor`, render target Babylon | Mesmos helper, modo e espaço em documento de nível superior; preparação prévia | Manter a entrada do candidato e a guarda de suspensão já corrigida |
| Câmera e scheduler | Câmera convencional substituída pela XR; loop da aplicação | XR com câmeras por olho, planos 0,055 a 100 m; guarda permite render durante XR | Registros e emulação medem pose, viewports e matrizes. Não demonstram apresentação nas lentes |
| Camada WebGL | `{framebufferScaleFactor:.65}`; demais opções omitidas | Perfil inicial `{framebufferScaleFactor:.65,antialias:false,depth:true,stencil:true,alpha:false}` | Única variável gráfica da comparação visual principal. O novo padrão aplica a configuração pública antiga; parâmetro `target=previous` mantém as opções anteriores |
| Cena e render | Mesmo total de triângulos, outro manifesto GLB | GLB atual, perfil Desempenho, sombras desligadas | `scene=cubes` troca o conteúdo visível pelo piso e dois cubos dentro do mesmo contexto, camada e scheduler. O GLB continua carregado nessa variante |
| Hospedagem | HTTPS Sites, iframe de mesma origem | HTTPS Vercel, entrada direta e permissão XR para a própria origem | Destino novo tem a mesma política de permissão da entrada dedicada. Nenhuma causa de hospedagem foi comprovada |

A consulta técnica usou a implementação correspondente do [Babylon 9.30.0](https://github.com/BabylonJS/Babylon.js/blob/9.30.0/packages/dev/core/src/XR/webXRManagedOutputCanvas.ts), a [especificação WebXR](https://immersive-web.github.io/webxr/) e a [documentação Meta do fluxo WebXR](https://developers.meta.com/vr/documentation/web/webxr-workflow/). Consulta em 02/12/2026. No Babylon, a camada nativa recebe essas opções em `new XRWebGLLayer`. O evento de render da cena marca trabalho da aplicação. A evidência disponível termina antes da apresentação óptica.

## D. Causa e diagnóstico

O defeito anterior da guarda de suspensão é reproduzível em emulação. A falha física descrita nesta operação tem render registrado e sua causa ainda está aberta. O experimento controla as opções do render target. O manifesto da referência indica 113.018.392 bytes e SHA-256 `7cf0a55a4a0bf489e51ec85426c8c6696a031ef8ea8b1402f881d362ee8ab7c0`. O primeiro segmento público coincide com seu próprio manifesto. Nos JSONs GLB, ambos têm 2.330.138 triângulos instanciados, 57 definições de malha, 43 materiais, 2 texturas e zero luz embutida declarada. Contagens da cena Babylon em execução são maiores porque incluem colisores, auxiliares, luzes e texturas do aplicativo. A comparação não mede memória de GPU ou tempo por olho no Quest.

## E. Implementação

`scripts/build-quest.mjs` deriva a entrada isolada. `apps/quest/session.js` e `diagnostic-scene.js` registram a camada ativa, projeções, pose, olhos, viewports, presença de framebuffer quando exposto pelo runtime, opções e movimento virtual. O registro é local e copiável depois da saída. Render da cena e confirmação física são eventos distintos. A tela registra o commit do build.

## F. Navegação sentada

Com a vista horizontal, o analógico esquerdo avança, recua e desloca lateralmente com o elipsoide existente e velocidade de até 1,35 m/s. O direito gira 30° e precisa retornar à região neutra para outro giro. O código exige rastreamento e arma cada lado separadamente. Os registros incluem pose antes e depois do primeiro deslocamento efetivo e da primeira rotação. A câmera preserva o rastreamento nativo, com ajuste de altura no painel. Fora de VR, a locomoção depende dos botões da página no Quest Browser.

## G. Interações

O grip abre o painel e pausa o movimento. O gatilho e o raio do controle operam o painel existente, com salas, fichas R01–R05, problema e proposta, portas, passeio e saída. A leitura, a seleção e o conforto dentro do headset aguardam homologação física.

## H. Arquivos-base

- `SAFEVISION_V03_PLANTAS_2D.pdf`: três pranchas A1, 252.206 bytes, SHA-256 `68b62a86febada08ce1bf62545437b521abe642a551f0a641aa172b047cbbd9f`.
- `SAFEVISION_V03_DETALHE_TECNICO_R03.pdf`: uma prancha A1, 93.494 bytes, SHA-256 `2f6541770428731310ae5089034c5f76e063a8ba9fedf005ea024dfa4a55e316`.

Origem dos dois PDFs: `INTEGRACAO_CONTROLADA_ETAPA6_20261115/04_DOCUMENTACAO_E_PRANCHAS/04_PRANCHAS_DERIVADAS/PDF`. A cópia avulsa da planta na Área de Trabalho pesa 252.196 bytes e diverge do hash da Etapa 6. O arquivo V02 `SAFEVISION_Planta_300m2_Odonto_Estetica_V02.pdf` é a base acadêmica conceitual anterior com cinco folhas A2. A folha intitulada Planta Arquitetônica Original do conjunto V03 reproduz a arquitetura demonstrativa em planta derivada. Não foi identificado um projeto executivo independente de engenheiro.

O build de ensaio aceita `SAFEVISION_DEMO_PDF_DIR`, confere o inventário e disponibiliza o PDF vetorial, abertura em nova aba e download. O Studio reaproveita a validação de conteúdo com **Utilizar arquivos demonstrativos**. O fluxo local usa **Clínica ÁUREA → Arquivos-base → Abrir o modelo correspondente → Voltar à clínica**. Para o roteiro institucional, abra **Apresentação** e use a etapa da Clínica ÁUREA para acessar a documentação. A publicação dos PDFs exige autorização de divulgação.

## I. Ensaios

O ensaio de motor verificou seis cenários, incluindo zona neutra, limitação de passo, mapeamento XR e colisor F060. Em Chrome e Meta IWER foram verificados sessão estéreo, pose, movimento da câmera, giro virtual, menu pelo grip, saída, reentrada e recuperação de recusa ou interrupção. O emulador não expõe framebuffer nativo. A QA documental verificou abertura na plataforma, links de download e seus hashes, ida e volta do modelo e reconhecimento pelo Studio.

O A/B HTTPS dos cubos apresentou, em ambos os perfis emulados, duas projeções finitas, viewports de 640 × 720 por olho, piso e os dois cubos na lista de malhas ativas. O runtime emulado relatou antialias ligado no perfil V03 e desligado no anterior. Isso demonstra que a opção foi recebida e que ambos os perfis processaram a cena no emulador. [Evidência A/B](evidencias-quest2/recuperacao-cubos-https.json).

No próprio endereço de recuperação, o ensaio da clínica confirmou 66 renders em 650 ms com suspensão e documento oculto induzidos, três sessões, mudança efetiva de pose e orientação, recuperação de falhas e navegação touch sem XR. [Diagnóstico do ensaio HTTPS](evidencias-quest2/recuperacao-clinica-https.json).

## J. Integridade e preservação

42/42 arquivos protegidos verificados por HTTPS e sete segmentos recompostos para 113.018.368 bytes, SHA-256 `911f6af402a19aca8b6825ab6df840b56d3100089cbb69e4c0d4a705588402f0`. O diff dos diretórios `apps/viewer` e `supabase` está vazio. O candidato isolado não serve a configuração de conta ou os PDFs. Nenhuma migração, Auth ou política RLS foi alterada. [Integridade HTTPS](evidencias-quest2/integridade-recuperacao-https.json).

## K. Acesso

Abra [o endereço principal da homologação](https://safevision-quest2-recovery.vercel.app/vr/index.html). Se necessário, use [Piso e cubos](https://safevision-quest2-recovery.vercel.app/vr/index.html?scene=cubes) ou [Camada do candidato anterior](https://safevision-quest2-recovery.vercel.app/vr/index.html?target=previous). O teste de cubos aceita as duas configurações e permite comparar opções de camada sem alternar o conteúdo. Para a documentação local no Windows, execute [ABRIR_ENSAIO_DOCUMENTAL.cmd](../scripts/ABRIR_ENSAIO_DOCUMENTAL.cmd), mantenha a janela aberta e acesse [Clínica ÁUREA](http://127.0.0.1:4181/#aurea).

Branch `hotfix/quest2-render-pipeline-v2`, [PR #15 em rascunho](https://github.com/pyedro027/safevision-platform/pull/15) baseado na branch do PR #14. O commit do deploy contém o mesmo código executado pelos ensaios WebXR. Os commits subsequentes acrescentam verificação, evidências e o roteiro local de ensaio.

## L. Aceite físico e contingência

No Quest Browser, sentado, confirme imagem em cada olho, rastreamento, avanço e lateral com o controle esquerdo, giro com o direito, parada ao centralizar, menu e seleção, saída e reentrada. Se persistir tela preta, saia e acione **Piso e cubos**. Se os cubos aparecerem, a prioridade passa para recursos e visibilidade da clínica. Se também falharem, repita com a camada anterior e copie o diagnóstico. A opção com cubos retém o GLB em memória. Um cenário com o mesmo caminho XR sem carregar os recursos da clínica continua pendente para isolar pressão de memória.

Para a apresentação, a V03 do Sites é contingência de imagem e rastreamento conforme o teste do proprietário. A edição convencional pode demonstrar plantas, exploração, R01–R05, inspeções e relatórios sem depender do Quest. O novo candidato continua pendente de aceite físico e a causa da tela preta permanece em investigação.
