'use strict';

const $ = (selector) => document.querySelector(selector);
const $$ = (selector) => [...document.querySelectorAll(selector)];

/* Case study panel */
const dialog = $('#case');
const body = $('#case-body');
const artwork = $$('button.art .z');

function showCase(index, target) {
  const art = document.createElement('div');
  art.className = 'art';
  art.append(artwork[index].cloneNode(true));
  body.replaceChildren(art, $(`#case-${index}`).content.cloneNode(true));

  if (!dialog.open) {
    // Lock the page behind the panel without letting it shift sideways.
    const scrollbar = window.innerWidth - document.documentElement.clientWidth;
    document.documentElement.style.overflow = 'hidden';
    document.body.style.paddingRight = `${scrollbar}px`;
    dialog.showModal();
  }
  dialog.scrollTop = 0;
  if (target) body.querySelector(`#${target}`).scrollIntoView({ block: 'center' });
}

$$('[data-open]').forEach((button) => {
  button.addEventListener('click', () => showCase(Number(button.dataset.open), button.dataset.to));
});

dialog.addEventListener('click', (event) => {
  const next = event.target.closest('[data-next]');
  if (next) {
    showCase(Number(next.dataset.next));
    $('#case-close').focus({ preventScroll: true });
  } else if (event.target === dialog || event.target.closest('#case-close')) {
    dialog.close();
  }
});

dialog.addEventListener('close', () => {
  document.documentElement.style.overflow = '';
  document.body.style.paddingRight = '';
});

/* Mobile menu */
const nav = $('#nav');
const burger = $('#burger');

function setMenu(open) {
  nav.classList.toggle('open', open);
  burger.setAttribute('aria-expanded', String(open));
}

burger.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
nav.addEventListener('click', (event) => {
  if (event.target.closest('a')) setMenu(false);
});
document.addEventListener('click', (event) => {
  if (!event.target.closest('header')) setMenu(false);
});
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    setMenu(false);
    burger.focus();
  }
});

/* Highlight the current section in the navigation */
const links = $$('#nav a[href^="#"]');
const sections = links.map((link) => $(link.getAttribute('href')));

function markCurrent() {
  const atEnd = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4;
  let current = -1;
  sections.forEach((section, index) => {
    if (section.getBoundingClientRect().top < window.innerHeight * 0.4) current = index;
  });
  if (window.scrollY < 120) current = -1;
  if (atEnd) current = sections.length - 1;
  links.forEach((link, index) => {
    if (index === current) link.setAttribute('aria-current', 'true');
    else link.removeAttribute('aria-current');
  });
}

window.addEventListener('scroll', markCurrent, { passive: true });
markCurrent();
