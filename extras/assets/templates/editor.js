/* Renders every [data-editor] (code with gutter, guides, cursor, minimap, hover), every
   [data-snippet] (a variant card's numbered code) and every [data-markdown] preview, then sets
   window.__ready. screenshots/window.py and variants/cards.py write their configuration. */
(() => {
  'use strict';
  const { highlight } = window.PenumbraHighlight;
  const px = (v) => parseFloat(v) || 0;

  function indentOf(raw, tab) {
    let n = 0;
    for (const ch of raw) { if (ch === ' ') n++; else if (ch === '\t') n += tab; else return n; }
    return -1; // blank line
  }

  function renderEditor(host) {
    const cfg = JSON.parse(host.dataset.editor);
    const tab = cfg.tabSize;
    const raw = cfg.code.replace(/\n$/, '').split('\n');
    const lines = highlight(cfg.code.replace(/\n$/, ''), cfg.lang);
    const first = cfg.firstLine;
    const cs = getComputedStyle(host);
    const lh = px(cs.getPropertyValue('--code-lh'));
    host.style.setProperty('--tab-size', tab);
    host.classList.add('ed');
    if (first > 1) host.classList.add('is-scrolled');

    const gutter = document.createElement('div'); gutter.className = 'ed-gutter';
    const text = document.createElement('div'); text.className = 'ed-text';
    const scroll = document.createElement('div'); scroll.className = 'ed-scroll';
    const minimap = document.createElement('canvas'); minimap.className = 'ed-minimap';
    const shadow = document.createElement('div'); shadow.className = 'ed-shadow';
    host.append(gutter, text, minimap, shadow);
    text.append(scroll);

    const top = (line) => (line - first) * lh;          // y of a 1-based line in the viewport
    const cur = { line: cfg.cursor[0], col: cfg.cursor[1] };

    // gutter
    const gscroll = document.createElement('div');
    gscroll.style.position = 'absolute'; gscroll.style.left = 0; gscroll.style.right = 0; gscroll.style.top = `${top(1)}px`;
    gscroll.innerHTML = raw.map((_, i) => `<div class="ln${cur.line === i + 1 ? ' is-current' : ''}">${i + 1}</div>`).join('');
    gutter.append(gscroll);
    for (const [ln, kind] of Object.entries(cfg.gutter)) {
      const d = document.createElement('div');
      d.className = `deco ${kind}`;
      d.style.top = `${top(+ln)}px`;
      d.style.height = `${lh}px`;
      gutter.append(d);
    }

    // lines + boxes
    scroll.style.top = `${top(1)}px`;
    const box = (cls, line, c0, c1) => {
      const b = document.createElement('div');
      b.className = `ed-box ${cls}`;
      b.style.top = `${(line - 1) * lh}px`;
      if (c1 !== undefined) { b.style.left = `calc(${c0}ch + 2px)`; b.style.width = `${c1 - c0}ch`; }
      scroll.append(b);
    };
    box('current', cur.line);
    for (const [ln, c0, c1] of cfg.selection) box('sel', ln, c0, c1);
    if (cfg.wordHighlight) {
      const s = raw[cur.line - 1] || '';
      let a = cur.col, b = cur.col;
      while (a > 0 && /\w/.test(s[a - 1])) a--;
      while (b < s.length && /\w/.test(s[b])) b++;
      const word = s.slice(a, b);
      if (word) {
        const re = new RegExp(`\\b${word}\\b`, 'g');
        raw.forEach((l, i) => { let m; while ((m = re.exec(l))) box('word', i + 1, m.index, m.index + word.length); });
      }
    }

    // indent guides
    const ind = raw.map((l) => indentOf(l, tab));
    for (let i = 0; i < ind.length; i++) {
      if (ind[i] >= 0) continue;
      let p = i - 1; while (p >= 0 && ind[p] < 0) p--;
      let n = i + 1; while (n < ind.length && ind[n] < 0) n++;
      ind[i] = Math.min(p >= 0 ? Math.abs(ind[p]) : 0, n < ind.length ? Math.abs(ind[n]) : 0);
    }
    let active = null;
    const lvl = Math.max(ind[cur.line - 1] - tab, 0);
    let from = cur.line - 1, to = cur.line - 1;
    while (from > 0 && ind[from - 1] > lvl) from--;
    while (to < ind.length - 1 && ind[to + 1] > lvl) to++;
    if (ind[cur.line - 1] > 0) active = { col: lvl, from, to };
    ind.forEach((n, i) => {
      for (let c = 0; c < n; c += tab) {
        const g = document.createElement('div');
        g.className = 'ed-guide' + (active && c === active.col && i >= active.from && i <= active.to ? ' is-active' : '');
        g.style.top = `${i * lh}px`; g.style.height = `${lh}px`; g.style.left = `calc(${c}ch + 2px)`;
        scroll.append(g);
      }
    });

    const body = document.createElement('div');
    body.innerHTML = lines.map((l) => `<div class="ed-line">${l || ' '}</div>`).join('');
    scroll.append(body);

    const caret = document.createElement('div'); caret.className = 'ed-cursor';
    caret.style.top = `${(cur.line - 1) * lh}px`; caret.style.left = `calc(${cur.col}ch + 1px)`;
    scroll.append(caret);

    // hover widget
    if (cfg.hover) {
      const h = document.createElement('div'); h.className = 'hover';
      h.innerHTML = `<div class="sig">${highlight(cfg.hover.code, cfg.lang).join('\n')}</div>`;
      scroll.append(h);
      h.style.left = `calc(${cfg.hover.col}ch - 8px)`;
      h.style.top = `${(cfg.hover.line - 1) * lh - h.offsetHeight - 2}px`;
    }

    // minimap: one block per character, coloured like its token
    const dpr = window.devicePixelRatio || 1;
    const W = minimap.clientWidth || px(cs.getPropertyValue('--minimap-w'));
    const H = host.clientHeight;
    minimap.width = Math.round(W * dpr); minimap.height = Math.round(H * dpr);
    minimap.style.width = `${W}px`; minimap.style.height = `${H}px`;
    const ctx = minimap.getContext('2d');
    ctx.scale(dpr, dpr);
    const cw = 1.35, rh = 3, x0 = 6;
    [...body.children].forEach((lineEl, i) => {
      let col = 0;
      const walk = (node, color) => {
        if (node.nodeType === 3) {
          for (const ch of node.textContent) {
            if (ch === '\t') { col += tab; continue; }
            if (ch !== ' ') { ctx.fillStyle = color; ctx.globalAlpha = .62; ctx.fillRect(x0 + col * cw, 2 + i * rh, cw, rh - .6); }
            col++;
          }
        } else node.childNodes.forEach((n) => walk(n, getComputedStyle(node).color));
      };
      walk(lineEl, getComputedStyle(lineEl).color);
    });
    ctx.globalAlpha = 1;
    const visible = Math.floor(text.clientHeight / lh);
    ctx.fillStyle = getComputedStyle(document.body).getPropertyValue('--minimap-slider');
    ctx.fillRect(0, 2 + (first - 1) * rh, W, visible * rh);
  }

  document.querySelectorAll('[data-editor]').forEach(renderEditor);

  document.querySelectorAll('[data-snippet]').forEach((el) => {
    const cfg = JSON.parse(el.dataset.snippet);
    el.innerHTML = highlight(cfg.code, cfg.lang)
      .map((line, i) => `<div><span class="ln">${cfg.firstLine + i}</span>${line}</div>`)
      .join('');
  });

  document.querySelectorAll('[data-markdown]').forEach((el) => {
    el.innerHTML = window.marked.parse(el.querySelector('script').textContent, { gfm: true });
    el.querySelectorAll('pre code').forEach((code) => {
      const lang = ((code.className.match(/language-(\S+)/) || [])[1]) || '';
      code.innerHTML = highlight(code.textContent.replace(/\n$/, ''), lang).join('\n');
    });
  });

  window.__ready = true;
})();
