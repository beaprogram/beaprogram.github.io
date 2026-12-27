// Mobile navigation, then the screenshot and video viewer.
// The page works without JavaScript: the viewer links open the files directly.
// Without this script the navigation links stay visible (see styles.css).
(function () {
  var header = document.querySelector('.site-header');
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('site-menu');
  if (!header || !toggle || !menu) return;

  // Keep in step with the max-width breakpoint in styles.css.
  var mobile = window.matchMedia('(max-width: 719.98px)');

  function isOpen() {
    return toggle.getAttribute('aria-expanded') === 'true';
  }

  function setOpen(open) {
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  document.documentElement.classList.add('nav-ready');

  toggle.addEventListener('click', function () {
    setOpen(!isOpen());
  });

  // Close after choosing a link.
  menu.addEventListener('click', function (event) {
    if (event.target.closest('a')) setOpen(false);
  });

  // Escape closes the menu and returns focus to the button.
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && isOpen()) {
      setOpen(false);
      toggle.focus();
    }
  });

  // Close when focus or a click moves outside the header.
  header.addEventListener('focusout', function (event) {
    if (isOpen() && event.relatedTarget && !header.contains(event.relatedTarget)) {
      setOpen(false);
    }
  });

  document.addEventListener('click', function (event) {
    if (isOpen() && !header.contains(event.target)) setOpen(false);
  });

  // Reset when the layout switches between mobile and desktop.
  mobile.addEventListener('change', function () {
    setOpen(false);
  });
})();

// Screenshot and video viewer, built on the native dialog element,
// which keeps focus inside, closes with Escape and returns focus.
(function () {
  if (!window.HTMLDialogElement) return;

  var dialog, stage, caption, previous, next, items = [], index = 0;

  function button(text, action) {
    var element = document.createElement('button');
    element.type = 'button';
    element.className = 'button';
    element.textContent = text;
    element.addEventListener('click', action);
    return element;
  }

  function build() {
    dialog = document.createElement('dialog');
    dialog.className = 'viewer';
    dialog.setAttribute('aria-labelledby', 'viewer-caption');
    var bar = document.createElement('div');
    bar.className = 'viewer__bar';
    previous = button('Previous', function () { show(index - 1); });
    next = button('Next', function () { show(index + 1); });
    bar.append(previous, next, button('Close', function () { dialog.close(); }));
    stage = document.createElement('div');
    stage.className = 'viewer__stage';
    stage.tabIndex = 0;
    caption = document.createElement('p');
    caption.className = 'viewer__caption';
    caption.id = 'viewer-caption';
    caption.setAttribute('aria-live', 'polite');
    dialog.append(bar, stage, caption);
    document.body.append(dialog);
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog) dialog.close();
    });
    dialog.addEventListener('close', function () { stage.replaceChildren(); });
    dialog.addEventListener('keydown', function (event) {
      if (event.target.tagName === 'VIDEO') return;
      if (event.key === 'ArrowRight' && index < items.length - 1) show(index + 1);
      if (event.key === 'ArrowLeft' && index > 0) show(index - 1);
    });
  }

  function show(position) {
    index = position;
    var item = items[index];
    var media = document.createElement(item.video ? 'video' : 'img');
    media.src = item.src;
    if (item.video) {
      media.controls = true;
      media.autoplay = true;
      media.muted = true;
      media.playsInline = true;
      media.poster = item.poster;
    } else {
      media.alt = '';
    }
    stage.replaceChildren(media);
    stage.scrollTo(0, 0);
    caption.textContent = item.caption;
    previous.hidden = next.hidden = items.length < 2;
    previous.disabled = index === 0;
    next.disabled = index === items.length - 1;
  }

  document.addEventListener('click', function (event) {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.button) return;
    var link = event.target.closest('a[data-gallery], a[data-video], a.shot');
    if (!link) return;
    event.preventDefault();
    var source = link.dataset.gallery
      ? document.querySelector('a.shot[data-gallery="' + link.dataset.gallery + '"]')
      : link;
    items = [{
      src: source.getAttribute('href'),
      caption: source.dataset.caption,
      video: 'video' in source.dataset,
      poster: source.dataset.poster
    }].concat(JSON.parse(source.dataset.steps || '[]').map(function (step) {
      return { src: step[0], caption: step[1] };
    }));
    if (!dialog) build();
    show(0);
    dialog.showModal();
  });
})();
