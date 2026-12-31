(() => {
  'use strict';

  const KEY = 'yai_zen_mode_v1';

  function isTypingTarget(el) {
    if (!el) return false;
    const tag = (el.tagName || '').toLowerCase();
    return tag === 'input' || tag === 'textarea' || tag === 'select' || Boolean(el.isContentEditable);
  }

  function applyZen(on) {
    if (on) {
      document.documentElement.dataset.zen = 'on';
    } else {
      delete document.documentElement.dataset.zen;
    }
    try {
      localStorage.setItem(KEY, on ? 'on' : 'off');
    } catch (_) {
      /* private mode / blocked storage */
    }
    document.querySelectorAll('[data-zen-toggle]').forEach((btn) => {
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  function toggleZen() {
    applyZen(document.documentElement.dataset.zen !== 'on');
  }

  function init() {
    const saved = (() => {
      try {
        return localStorage.getItem(KEY) === 'on';
      } catch (_) {
        return false;
      }
    })();
    applyZen(saved);

    document.querySelectorAll('[data-zen-toggle]').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        toggleZen();
      });
    });

    if (!document.querySelector('.zen-exit-pill')) {
      const pill = document.createElement('button');
      pill.type = 'button';
      pill.className = 'zen-exit-pill no-print';
      pill.setAttribute('aria-label', 'Exit Zen Focus Mode');
      pill.innerHTML = 'Exit Zen <kbd>Z</kbd>';
      pill.addEventListener('click', () => applyZen(false));
      document.body.appendChild(pill);
    }

    document.addEventListener('keydown', (e) => {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      if (isTypingTarget(e.target)) {
        if (e.key === 'Escape' && e.target.blur) e.target.blur();
        return;
      }
      const k = e.key.toLowerCase();
      if (k === 'z') {
        e.preventDefault();
        toggleZen();
      } else if (e.key === 'Escape' && document.documentElement.dataset.zen === 'on') {
        e.preventDefault();
        applyZen(false);
      } else if (e.key === '/') {
        const search = document.getElementById('searchBox');
        if (search) {
          e.preventDefault();
          search.focus();
        }
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
