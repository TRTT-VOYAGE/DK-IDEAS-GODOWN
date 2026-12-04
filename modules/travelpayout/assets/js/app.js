(function () {
  'use strict';
  const grid = document.getElementById('partner-grid');
  const search = document.getElementById('partner-search');
  const filters = document.getElementById('category-filters');
  const count = document.getElementById('catalog-count');
  const empty = document.getElementById('empty-state');
  let partners = [];
  let activeCategory = 'All';

  const symbols = {
    'Flights': '✈', 'Transfers': '↗', 'Mobility & Rentals': '⌁',
    'eSIM & Connectivity': '▤', 'Experiences': '✦',
    'Flight Support': '盾', 'Luggage Storage': '▣'
  };

  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function buildFilters(categories) {
    const allButton = filters.querySelector('[data-category="All"]');
    allButton.addEventListener('click', function () {
      activeCategory = 'All';
      filters.querySelectorAll('button').forEach(function (item) {
        const selected = item.dataset.category === 'All';
        item.classList.toggle('is-active', selected);
        item.setAttribute('aria-pressed', String(selected));
      });
      render();
    });
    categories.forEach(function (category) {
      const button = element('button', 'filter-chip', category);
      button.type = 'button';
      button.dataset.category = category;
      button.setAttribute('aria-pressed', 'false');
      button.addEventListener('click', function () {
        activeCategory = category;
        filters.querySelectorAll('button').forEach(function (item) {
          const selected = item.dataset.category === category;
          item.classList.toggle('is-active', selected);
          item.setAttribute('aria-pressed', String(selected));
        });
        render();
      });
      filters.appendChild(button);
    });
  }

  function makeCard(partner) {
    const card = element('article', 'partner-card');
    const top = element('div', 'card-top');
    top.appendChild(element('span', 'partner-symbol', symbols[partner.category] || '◇'));
    top.appendChild(element('span', 'category-label', partner.category.toUpperCase()));
    card.appendChild(top);
    card.appendChild(element('h3', '', partner.name));
    card.appendChild(element('p', 'partner-placement', partner.placement));
    card.appendChild(element('p', 'partner-description', partner.description));

    const actions = element('div', 'card-actions');
    const link = element('a', 'partner-link', 'Visit partner ↗');
    link.href = partner.shortUrl;
    link.target = '_blank';
    link.rel = 'sponsored nofollow noopener noreferrer';
    link.referrerPolicy = 'strict-origin-when-cross-origin';
    link.setAttribute('aria-label', 'Open ' + partner.name + ' in a new tab');
    actions.appendChild(link);
    actions.appendChild(element('span', 'tracking-note', 'Partner link · 787950'));
    card.appendChild(actions);
    return card;
  }

  function render() {
    const term = search.value.trim().toLocaleLowerCase();
    const visible = partners.filter(function (partner) {
      const categoryMatch = activeCategory === 'All' || partner.category === activeCategory;
      const text = [partner.name, partner.placement, partner.category, partner.description].join(' ').toLocaleLowerCase();
      return categoryMatch && (!term || text.includes(term));
    });
    grid.replaceChildren();
    visible.forEach(function (partner) { grid.appendChild(makeCard(partner)); });
    count.textContent = visible.length + ' of ' + partners.length + ' partners';
    empty.hidden = visible.length !== 0;
    grid.setAttribute('aria-busy', 'false');
  }

  async function init() {
    try {
      const response = await fetch('./data/partners.json', { cache: 'no-cache' });
      if (!response.ok) throw new Error('Partner directory could not be loaded.');
      const data = await response.json();
      if (data.marker !== '787950' || !Array.isArray(data.partners) || data.partners.length !== 40) {
        throw new Error('Partner directory validation failed.');
      }
      partners = data.partners;
      buildFilters(data.categories);
      search.addEventListener('input', render);
      document.getElementById('year').textContent = String(new Date().getFullYear());
      render();
    } catch (error) {
      grid.replaceChildren(element('p', 'noscript', 'The partner directory is temporarily unavailable. Please try again later.'));
      grid.setAttribute('aria-busy', 'false');
      count.textContent = 'Directory unavailable';
    }
  }

  init();
})();
