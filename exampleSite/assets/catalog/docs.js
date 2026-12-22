const index = document.querySelector('[data-index]');
const menu = document.querySelector('.pd-menu');
const disclosure = menu.querySelector('details');
const narrow = matchMedia('(max-width: 70rem)');
function adaptMenu() {
  disclosure.open = !narrow.matches;
  const active = menu.querySelector('[aria-current="page"]');
  if (!narrow.matches && active) {
    menu.scrollTop += active.getBoundingClientRect().top - menu.getBoundingClientRect().top - menu.clientHeight / 2;
  }
}
adaptMenu();
narrow.addEventListener('change', adaptMenu);

if (index) {
  function openLegacyLink() {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.matches('[data-index] .pd-row')) location.replace(target.href);
  }
  openLegacyLink();
  window.addEventListener('hashchange', openLegacyLink);
}

const filter = menu.querySelector('[data-filter]');
const input = filter.querySelector('input');
filter.hidden = false;
const normalize = text => text.toLocaleLowerCase('nb').trim();
function updateResults() {
  const query = normalize(input.value);
  let count = 0;
  for (const group of menu.querySelectorAll('[data-nav-group]')) {
    const heading = group.querySelector('.pd-group').textContent;
    for (const item of group.querySelectorAll('li')) {
      const row = index && document.getElementById(item.dataset.pattern);
      const words = [heading, item.textContent, item.dataset.search, row?.textContent].join(' ');
      item.hidden = !normalize(words).includes(query);
      if (row) row.hidden = item.hidden;
      if (!item.hidden) count++;
    }
    group.hidden = !group.querySelector('li:not([hidden])');
  }
  for (const group of document.querySelectorAll('[data-results]')) {
    group.hidden = !group.querySelector('.pd-row:not([hidden])');
  }
  filter.querySelector('[role=status]').textContent = query ? (count ? count + ' treff' : 'Ingen treff. Prøv et annet søkeord.') : '';
  if (!index && query) disclosure.open = true;
}
input.addEventListener('input', updateResults);
window.addEventListener('pageshow', updateResults);
const copy = document.querySelector('[data-copy]');
if (copy && navigator.clipboard?.writeText) {
  copy.hidden = false;
  copy.addEventListener('click', async () => {
    const status = document.querySelector('.pd-status');
    try {
      await navigator.clipboard.writeText(document.querySelector('.pd-code code').textContent);
      status.textContent = 'Koden er kopiert.';
    } catch {
      status.textContent = 'Kunne ikke kopiere automatisk. Marker koden og kopier den manuelt.';
    }
  });
}
