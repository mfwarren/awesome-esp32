const $ = s => document.querySelector(s);
const all = s => [...document.querySelectorAll(s)];
const storageKey = 'awesome-esp32:saved';
let saved = new Set();
try { saved = new Set(JSON.parse(localStorage.getItem(storageKey) || '[]')); } catch {}
function bookmarks() {
  $('#tally').textContent = saved.size ? '(' + saved.size + ')' : '';
  for (const button of all('[data-save]')) {
    const active = saved.has(button.dataset.save);
    button.setAttribute('aria-pressed', active);
    button.title = active ? 'Remove from saved' : 'Save project';
  }
}
bookmarks();
for (const button of all('[data-save]')) {
  button.onclick = () => {
    const id = button.dataset.save;
    if (saved.has(id)) saved.delete(id);
    else saved.add(id);
    try { localStorage.setItem(storageKey, JSON.stringify([...saved])); } catch {}
    bookmarks();
    if ($('#filters')) render();
  };
}

const cards = all('article');
const fields = ['q','chip','topic','level','sort'];
const tabs = all('button[data-kind]');
const params = new URLSearchParams(location.search);
const savedOnly = params.has('saved');
let kind = '';
const normalize = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
function render() {
  const state = Object.fromEntries(fields.map(id => [id, $('#' + id).value]));
  const query = state.q.trim().split(/\s+/).map(normalize);
  for (const tab of tabs) tab.setAttribute('aria-pressed', tab.dataset.kind === kind);
  const visible = cards.filter(card => {
    const d = card.dataset;
    card.hidden = (savedOnly && !saved.has(d.id)) || (kind && kind !== d.kind)
      || (state.chip && !d.chip.split(' ').includes(state.chip))
      || (state.topic && state.topic !== d.topic) || (state.level && state.level !== d.level)
      || !query.every(word => normalize(d.search).includes(word));
    return !card.hidden;
  });
  for (const card of visible) {
    const star = card.querySelector('.details span:last-child');
    const value = card.dataset.week;
    star.dataset.total ??= star.lastChild.textContent;
    star.dataset.label ??= star.title;
    star.lastChild.textContent = state.sort === 'week'
      ? (value === '' ? '—' : (Number(value)>0?'+':'')+value)
      : star.dataset.total;
    star.title = state.sort === 'week' ? 'Change in stars over seven days' : star.dataset.label;
  }
  if (state.sort === 'week') {
    const growth = card => card.dataset.week === '' ? -Infinity : Number(card.dataset.week);
    visible.sort((a,b) => growth(b) - growth(a));
  } else if (state.sort === 'stars') visible.sort((a,b) => b.dataset.stars - a.dataset.stars);
  else if (state.sort) visible.sort((a,b) => b.dataset[state.sort].localeCompare(a.dataset[state.sort]));
  visible.forEach(card => $('.grid').append(card));
  $('#count').textContent = visible.length + (visible.length === 1 ? ' project' : ' projects');
  $('#empty').hidden = visible.length > 0;
  $('#random').disabled = !visible.length;
  $('#random').onclick = () => visible[Math.floor(Math.random()*visible.length)]?.querySelector('a').click();
  $('#empty').innerHTML = savedOnly && !saved.size
    ? '<h2>No saved projects yet</h2><p>Use the bookmark on a project to save it in this browser.</p><a class="back" href="./">Explore projects →</a>'
    : '<h2>No matches</h2><p>Try fewer filters or a broader search.</p>';
  const filters = Object.entries({...state, kind}).filter(([,v]) => v);
  $('#clear').hidden = !filters.length;
  const url = new URL(location.href);
  url.search = new URLSearchParams(filters);
  if (savedOnly) url.searchParams.set('saved','1');
  history.replaceState(null,'',url);
}
if ($('#filters')) {
  if (savedOnly) {
    $('h1').textContent = 'Saved projects';
    $('.intro p').textContent = 'Your bookmarks are stored in this browser.';
    $('[data-nav=projects]').classList.remove('active');
    $('[data-nav=saved]').classList.add('active');
  }
  function load(search) {
    kind = tabs.find(b => b.dataset.kind === search.get('kind'))?.dataset.kind || '';
    for (const id of fields) {
      const field = $('#' + id);
      field.value = search.get(id) || '';
      if (!field.value) field.value = '';
      field.oninput = render;
    }
    render();
  }
  for (const tab of tabs) tab.onclick = () => { kind = tab.dataset.kind; render(); };
  $('#clear').onclick = () => load(new URLSearchParams());
  document.addEventListener('keydown', event => {
    if (event.key === '/' && event.target !== $('#q') && !event.metaKey && !event.ctrlKey) {
      event.preventDefault();
      $('#q').focus();
    }
  });
  load(params);
}
window.addEventListener('pageshow', e => { if(e.persisted) location.reload(); });
