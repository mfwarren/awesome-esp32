(() => {
  const byId = id => document.getElementById(id);
  const form = byId('criteria');
  const goal = byId('build');
  const needs = [...form.querySelectorAll('input')];
  const buttons = [...document.querySelectorAll('[data-compare]')];
  const chips = new Map(buttons.map(button => {
    const id = button.dataset.compare;
    const template = byId('pick-' + id);
    return [id, { template, name: template.dataset.name, features: template.dataset.features.split(' ') }];
  }));
  const all = [...chips.keys()];
  const table = document.querySelector('.sheet');
  const rows = [...table.querySelectorAll('tr')];
  const differences = byId('diff');
  const params = new URLSearchParams(location.search);
  let picks = [];
  let selected = [];

  function updateURL() {
    const url = new URL(location.href);
    const state = {
      build: goal.selectedIndex ? goal.value : '',
      need: needs.filter(n => n.checked).map(n => n.value).join(','),
      compare: selected.join(',') === picks.join(',') ? '' : selected.join(','),
      diff: differences.checked ? '1' : ''
    };
    for (const [name, value] of Object.entries(state)) {
      if (value) url.searchParams.set(name, value);
      else url.searchParams.delete(name);
    }
    history.replaceState(null, '', url);
  }

  function scrollHint() {
    byId('scroll-note').hidden = table.scrollWidth <= table.clientWidth;
  }

  // Move the selected columns in the DOM so the visual and screen reader order agree.
  function drawTable() {
    const active = new Set(selected);
    const order = [...selected, ...all.filter(id => !active.has(id))];
    for (const button of buttons) {
      const on = active.has(button.dataset.compare);
      button.setAttribute('aria-pressed', on);
      button.disabled = on && active.size === 1;
    }
    differences.disabled = selected.length === 1;
    byId('show-all').disabled = selected.length === all.length;
    byId('suggested').disabled = !picks.length || picks.join() === selected.join();
    byId('selection').textContent = selected.length + ' of ' + all.length + ' selected';
    for (const row of rows) {
      const cells = new Map([...row.cells].slice(1).map(c => [c.dataset.chip, c]));
      for (const id of order) {
        const cell = cells.get(id);
        cell.hidden = !active.has(id);
        row.append(cell);
      }
      const same = !row.querySelector('a') &&
        selected.every(id => cells.get(id).textContent === cells.get(selected[0]).textContent);
      row.hidden = row.parentElement.tagName === 'TBODY' && selected.length > 1 && differences.checked && same;
    }
    table.querySelector('table').style.setProperty('--columns', selected.length);
    table.scrollLeft = 0;
    scrollHint();
    updateURL();
  }

  function recommend() {
    const option = goal.selectedOptions[0];
    const candidates = option.dataset.choices.split(' ');
    const required = needs.filter(input => input.checked);
    const matches = (id, features) => features.every(input => chips.get(id).features.includes(input.value));
    const filtered = candidates.filter(id => matches(id, required));
    picks = filtered.slice(0, 4);
    const result = byId('recommendation');
    const alternatives = byId('alternatives');
    alternatives.replaceChildren();
    byId('result').classList.toggle('unmatched', !picks.length);
    if (picks.length) {
      const first = chips.get(picks[0]);
      result.replaceChildren(first.template.content.cloneNode(true));

      if (option.dataset.project) {
        // For finished products a generic dev kit may have the right chip but the wrong peripherals.
        result.querySelector('strong').textContent = 'For ' + option.textContent;
        result.querySelector('p').textContent = option.dataset.kit;
        const primary = result.querySelector('.primary');
        const secondary = result.querySelector('.pick-projects');
        secondary.href = primary.href;
        secondary.textContent = first.name + ' guide';
        primary.href = option.dataset.project + '.html';
        primary.textContent = 'Project & hardware →';
      }
      byId('buy-tip').textContent = option.dataset.tip;
      if (picks.length > 1) {
        alternatives.append('Also consider ');
        for (const id of picks.slice(1)) {
          const link = document.createElement('a');
          link.href = 'chip-' + id.toLowerCase() + '.html';
          link.textContent = chips.get(id).name;
          alternatives.append(link);
        }
      } else {
        alternatives.textContent = 'Only one match in this guide.';
      }
    } else {
      const title = document.createElement('h2');
      title.textContent = 'No exact match';
      const message = document.createElement('p');
      message.textContent = 'None of the chips we recommend for this build has every selected feature. The table shows the starting options for this project.';
      result.replaceChildren(title, message);
      byId('buy-tip').textContent = option.dataset.kit || option.dataset.tip;
      const removable = required.filter(n => candidates.some(id => matches(id, required.filter(f => f !== n))));
      for (const input of removable.length ? removable : [null]) {
        const clear = document.createElement('button');
        clear.type = 'button';
        clear.textContent = input ? 'Remove ' + input.parentElement.textContent : 'Clear required features';
        clear.onclick = () => {
          for (const n of needs) if (!input || n === input) n.checked = false;
          refresh();
          (input || goal).focus();
        };
        alternatives.append(clear);
      }
    }
    selected = picks.length ? [...picks] : candidates.slice(0, 4);
  }

  function refresh() {
    recommend();
    drawTable();
  }

  goal.value = params.get('build') || goal.options[0].value;
  if (!goal.value) goal.selectedIndex = 0;
  const initial = (params.get('need') || '').split(',');
  needs.forEach(input => { input.checked = initial.includes(input.value); });
  differences.checked = params.get('diff') === '1';
  form.onchange = refresh;
  form.onreset = event => {
    event.preventDefault();
    goal.selectedIndex = 0;
    needs.forEach(input => { input.checked = false; });
    differences.checked = false;
    refresh();
  };
  buttons.forEach(button => {
    button.onclick = () => {
      const id = button.dataset.compare;
      selected = selected.includes(id) ? selected.filter(key => key !== id) : [...selected, id];
      drawTable();
      if (selected.includes(id)) table.scrollLeft = table.scrollWidth;
    };
  });
  byId('suggested').onclick = () => { selected = [...picks]; drawTable(); };
  byId('show-all').onclick = () => { selected = [...all]; drawTable(); };
  differences.onchange = drawTable;
  window.addEventListener('resize', scrollHint);
  recommend();
  const manual = [...new Set((params.get('compare') || '').split(',').filter(id => chips.has(id)))];
  if (manual.length) selected = manual;
  byId('picker').hidden = false;
  byId('comparison-controls').hidden = false;
  drawTable();
})();
