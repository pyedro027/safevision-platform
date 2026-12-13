import { exploreLink } from './exploration.js';

import { codes, statuses, draftStore } from './inspection-store.js';
import { mountSync } from './inspection-sync.js';

const escape = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'}[c]));
const dateText = date => date ? new Date(date).toLocaleString('pt-BR') : 'Sem registro';
const scopeText = 'Rascunho salvo neste dispositivo';
const image = code => `<img class="case-photo" src="./media/${code.toLowerCase()}.webp" alt="Vista documentada do caso ${code}">`;
const back = '<a href="#inspecoes">Voltar às inspeções</a>';

function documented(card) {
  return `<small>${escape(card.local)}</small><h3>Problema documentado</h3><p>${escape(card.problema_identificado)}</p>
    <h3>Proposta documentada</h3><p>${escape(card.sugestao_correcao)}</p>`;
}

function report(cards, drafts, completed, enabled) {
  return `<div class="actions report-tools"><a href="#inspecoes">Editar inspeção</a><button id="print-report">Imprimir / salvar como PDF</button></div>
    <article class="inspection-report"><header class="report-cover"><small>SAFEVISION Platform · V1</small>
    <h1>Relatório de inspeção</h1><h2>Clínica ÁUREA · V03</h2><p>Registro demonstrativo das avaliações humanas sobre cinco situações documentadas antes da construção.</p>
    <img src="./media/aurea.webp" alt="Modelo da Clínica ÁUREA"><p>Gerado em ${dateText(new Date())} · ${completed} de 5 casos avaliados</p><p>${enabled ? 'Fonte: registros locais e cópias confirmadas anteriormente. Atualize em Inspeções para conferir a nuvem.' : 'Fonte: rascunhos deste navegador.'}</p>
    <ul>${cards.map(c => `<li>${c.codigo} · ${escape(c.nome_risco)} — ${escape(drafts[c.codigo].status)}</li>`).join('')}</ul></header>
    ${cards.map(c => {const d = drafts[c.codigo]; return `<section class="report-sheet"><small>Clínica ÁUREA · V03</small><h2>${c.codigo} · ${escape(c.nome_risco)}</h2>${image(c.codigo)}${documented(c)}
    <h3>Avaliação registrada</h3><p>${escape(d.status)} · ${dateText(d.date)} · ${origin(d, enabled)}</p><h4>Observações</h4><p class="record-text">${escape(d.notes || 'Sem observações registradas.')}</p><h4>Recomendação complementar</h4><p class="record-text">${escape(d.advice || 'Sem recomendação registrada.')}</p>
    </section>`;}).join('')}
    <footer><h3>Considerações finais</h3><p>Os status descrevem o andamento da inspeção. As propostas são conceituais e o documento demonstrativo requer revisão profissional para uso técnico.</p></footer></article>`;
}

const origin = (draft, enabled) => !draft.date ? 'Sem registro'
  : draft.pending === false ? 'Cópia confirmada na nuvem'
  : enabled ? 'Local · sincronização pendente' : 'Local';

export function mountInspection(screen, route, userId, client, config, temporary) {
  const life = new AbortController();
  let store;
  const versions = new Map();
  const conflict = 'O registro mudou em outra aba. Copie suas alterações e recarregue a ficha antes de continuar.';
  const code = route.split('/')[1];
  let saved;
  let cards;
  const root = document.createElement('div');
  screen.replaceChildren(root);
  function pending() {
    const form = root.querySelector('#evaluation');
    if (!form || !saved) return undefined;
    const values = Object.fromEntries(new FormData(form));
    return Object.keys(values).some(k => values[k] !== saved[k]) ? {route,userId,values,version:versions.get(code)} : undefined;
  }
  function clearButton(c) { return `<button class="secondary" data-clear="${c}">Limpar registro ${c}</button>`; }
  function draw() {

    const drafts = {};
    const invalid = [];
    try {
      store = draftStore(userId);
      for (const id of codes) {
        const raw = store.snapshot(id);
        versions.set(id, raw);
        try { drafts[id] = store.read(id, raw); } catch { invalid.push(id); }
      }
    } catch {
      root.innerHTML = '<h1>Rascunhos indisponíveis</h1><p role="alert">O navegador bloqueou o armazenamento. Confira as permissões e recarregue a página.</p>';
      return;
    }
    if (invalid.length) {
      root.innerHTML = `<h1>Rascunho indisponível</h1><p role="alert">Confira as permissões de armazenamento do navegador ou limpe o registro afetado.</p>${invalid.map(clearButton).join(' ')}`;
      return;
    }
    const completed = codes.filter(id => drafts[id].status === 'Avaliado').length;
    if (route === 'relatorios') {
      root.innerHTML = report(cards, drafts, completed, config && userId);
      root.querySelector('#print-report').onclick = () => window.print();
      return;
    }
    const card = cards.find(c => c.codigo === code);
    if (!card) {
      root.innerHTML = `<div class="intro"><h1>Inspeções</h1><p>Clínica ÁUREA · Modelo V03</p></div>
        <section class="panel"><h2>Resumo da inspeção</h2><p><strong>${completed} de 5 avaliados</strong> · ${5-completed} por concluir</p>
        <progress value="${completed}" max="5" aria-label="Casos avaliados"></progress><p>Rascunhos neste dispositivo · ${userId ? 'perfil atual' : 'visitante deste navegador'}</p>
        <div class="actions"><a class="button" href="#relatorios">Visualizar relatório</a><a href="${exploreLink('inspecoes')}">Abrir modelo 3D</a></div></section>
        <div class="case-grid">${cards.map(c => `<a class="case" href="#inspecoes/${c.codigo}">${image(c.codigo)}<div><small>${c.codigo} · ${escape(drafts[c.codigo].status)}</small><h3>${escape(c.nome_risco)}</h3><p>${escape(c.local)}</p><small>${origin(drafts[c.codigo], config && userId)}</small></div></a>`).join('')}</div>`;
      if (userId) root.prepend(mountSync({ userId, client, config, store, life, draw }));
      return;
    }
    const d = drafts[code];
    root.innerHTML = `${back}<h1>${code} · ${escape(card.nome_risco)}</h1><div class="inspection-grid"><section class="panel">${image(code)}${documented(card)}
      <a class="button" id="locate" href="${exploreLink(route,code)}">Visualizar ${code} em 3D</a></section>
      <form class="panel" id="evaluation"><h2>Avaliação do usuário</h2><p id="draft-origin">${origin(d, config && userId)}</p>
      <label>Status da avaliação<select name="status">${statuses.map(s => `<option ${s === d.status ? 'selected' : ''}>${s}</option>`).join('')}</select></label>
      <label for="inspection-notes">Observações</label><textarea id="inspection-notes" name="notes" maxlength="4000"></textarea>
      <label for="inspection-advice">Recomendação complementar</label><textarea id="inspection-advice" name="advice" maxlength="4000"></textarea>
      <p id="record-date">${dateText(d.date)}</p><div class="actions"><button>Salvar rascunho</button><a href="#relatorios">Ver relatório</a></div>
      <p role="status" id="save-message"></p></form></div>
      ${d.date ? clearButton(code) : ''}`;
    const form = root.querySelector('form');
    form.elements.notes.value = d.notes;
    form.elements.advice.value = d.advice;
    saved = d;
    if (temporary?.route === route && temporary.userId === userId) {
      versions.set(code, temporary.version);
      for (const [name,value] of Object.entries(temporary.values)) form.elements.namedItem(name).value = value;
      root.querySelector('#save-message').textContent = 'Edição retomada. As alterações ainda não foram salvas.';
      temporary = undefined;
    }
    try {
      const history = store.backups(code);
      if (history.length) {
        const details = document.createElement('details');
        const summary = document.createElement('summary');
        summary.textContent = 'Versões preservadas neste navegador';
        details.append(summary);
        for (const row of history.toReversed()) {
          const copy = document.createElement('p');
          copy.className = 'record-text';
          copy.textContent = [dateText(row.date), row.status, row.notes, row.advice].join('\n');
          details.append(copy);
        }
        form.after(details);
      }
    } catch { root.querySelector('#save-message').textContent = 'Não foi possível ler as versões preservadas.'; }
    form.onsubmit = event => {
      event.preventDefault();
      const data = Object.fromEntries(new FormData(form));
      try {
        if (store.snapshot(code) !== versions.get(code)) {
          root.querySelector('#save-message').textContent = conflict;
          return;
        }
        saved = store.save(code, data);
        versions.set(code, JSON.stringify(saved));
        root.querySelector("#draft-origin").textContent = config && userId ? "Local · sincronização pendente" : scopeText;
        root.querySelector('#record-date').textContent = dateText(saved.date);
        root.querySelector('#save-message').textContent = scopeText;
        if (!root.querySelector('[data-clear]')) root.insertAdjacentHTML('beforeend', clearButton(code));
      } catch { root.querySelector('#save-message').textContent = 'Falha ao salvar. Confira o armazenamento do navegador.'; }
    };

  }
  root.onclick = event => {
    const id = event.target.closest('[data-clear]')?.dataset.clear;
    if (!codes.includes(id) || !confirm(`Limpar o registro local de ${id}?`)) return;
    try {
      if (store.snapshot(id) !== versions.get(id)) {
        const message = root.querySelector('#save-message, [role="alert"]');
        message.textContent = conflict;
        return;
      }
      store.clear(id);
      draw();
    } catch { alert('O navegador bloqueou o armazenamento.'); }
  };
  root.innerHTML = '<p role="status">Carregando fichas oficiais…</p>';
  const signal = AbortSignal.any([life.signal, AbortSignal.timeout(20000)]);
  Promise.all(codes.map(async id => {
    const response = await fetch(`./clinica/WEB/data/fichas/${id}.json`, {signal});
    if (!response.ok) throw Error('Ficha indisponível');
    const c = await response.json();
    if (c.codigo !== id || !['nome_risco','local','problema_identificado','sugestao_correcao'].every(k => typeof c[k] === 'string')) throw Error('Ficha inválida');
    return c;
  })).then(result => { if (!life.signal.aborted) { cards = result; draw(); } }).catch(() => {
    if (!life.signal.aborted) root.innerHTML = '<p role="alert">Falha ao carregar as fichas oficiais. Recarregue a página para tentar novamente.</p>';
  });
  return {pending, dispose() {life.abort();}};
}
