/* Penumbra's tiny syntax highlighter, lifted from the landing page (js/main.js) and extended
   with Markdown and shell. highlight(src, lang) returns one HTML string per line, with tokens
   wrapped in <span class="tk tk-ROLE">. Roles: kw fn str num type var op com, plus md-*
   and sh-* classes for Markdown and shell. Colours come from CSS variables set by colours.py. */
(() => {
  'use strict';
  const words = (s) => new Set(s.split(' ').filter(Boolean));
  const LANG = {
    python: {
      comment: '(#[^\\n]*)',
      kw: words('and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield'),
      consts: words('True False None'),
      types: words('int float str bool bytes list dict tuple set object'),
      self: words('self cls'),
    },
    typescript: {
      comment: '(\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/)',
      kw: words('abstract as async await break case catch class const constructor continue declare default delete do else enum export extends finally for from function if implements import in instanceof interface keyof let new of private protected public readonly return satisfies static super switch throw try type typeof while yield'),
      consts: words('true false null undefined'),
      types: words('string number boolean void unknown never any bigint symbol object'),
      self: words('this'),
    },
  };

  const BODY = /("""[\s\S]*?"""|'''[\s\S]*?'''|[rfbRFB]{0,2}"(?:\\.|[^"\\\n])*"|[rfbRFB]{0,2}'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`)|(\b0[xX][\da-fA-F_]+\b|\b\d[\d_]*(?:\.\d[\d_]*)?(?:[eE][+-]?\d+)?\b)|(@[A-Za-z_][\w.]*)|([A-Za-z_$][\w$]*)|(:=|=>|->|\*\*|===|!==|==|!=|<=|>=|&&|\|\||\+=|-=|\*=|\/=|\.\.\.|[=+\-*/%<>!&|^~?])|(\s+)|([\s\S])/;
  const esc = (s) => s.replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));

  function tokenize(src, lang) {
    const L = LANG[lang];
    const re = new RegExp(L.comment + '|' + BODY.source, 'g');
    const kinds = ['com', 'str', 'num', 'fn', 'id', 'op', 'ws'];
    const toks = [];
    let m;
    while ((m = re.exec(src))) {
      let cls = null;
      for (let g = 1; g <= 7; g++) if (m[g] !== undefined) { cls = kinds[g - 1]; break; }
      toks.push({ t: m[0], cls });
    }
    const sig = (i, dir) => { for (let j = i + dir; j >= 0 && j < toks.length; j += dir) if (toks[j].cls !== 'ws') return toks[j]; return null; };

    toks.forEach((tk, i) => {
      if (tk.cls === 'op' && (tk.t === '<' || tk.t === '>')) {
        const before = toks[i - 1], after = toks[i + 1];
        if (!(before && before.cls === 'ws' && after && after.cls === 'ws')) tk.cls = null;
        return;
      }
      if (tk.cls !== 'id') return;
      const w = tk.t, prev = sig(i, -1), next = sig(i, 1);
      const afterDot = !!prev && prev.t === '.';
      const call = !!next && next.t === '(';
      const cap = /^[A-Z]/.test(w);
      const allCaps = /^[A-Z][A-Z0-9_]+$/.test(w);
      if (!afterDot && L.kw.has(w)) tk.cls = 'kw';
      else if (L.consts.has(w)) tk.cls = 'num';
      else if (L.self.has(w)) tk.cls = 'var';
      else if (prev && prev.cls === 'kw' && /^(def|function)$/.test(prev.t)) tk.cls = 'fn';
      else if (prev && prev.cls === 'kw' && /^(class|interface|type)$/.test(prev.t)) tk.cls = 'type';
      else if (lang !== 'python' && next && next.t === ':' && !afterDot && !cap) tk.cls = 'var';
      else if (call && (afterDot || !cap)) tk.cls = 'fn';
      else if (allCaps) tk.cls = 'num';
      else if (cap || L.types.has(w)) tk.cls = 'type';
      else if (afterDot) tk.cls = 'var';
      else tk.cls = null;
    });
    return toks;
  }

  function toLines(toks) {
    const lines = [''];
    for (const tk of toks) {
      tk.t.split('\n').forEach((part, k) => {
        if (k > 0) lines.push('');
        if (!part) return;
        const cls = tk.cls && tk.cls !== 'ws' && tk.cls !== 'id' ? tk.cls : null;
        lines[lines.length - 1] += cls ? `<span class="tk tk-${cls}">${esc(part)}</span>` : esc(part);
      });
    }
    return lines;
  }

  /* ---- shell ------------------------------------------------------------------------------ */
  const SH_KW = words('if then else elif fi for while until do done case esac in function return export local');
  function highlightShell(src) {
    return src.split('\n').map((line) => {
      let out = '', start = true;
      const re = /(#.*$)|("(?:\\.|[^"\\])*"|'[^']*')|(\$\{?[\w@#?*]+\}?)|(&&|\|\||[|;&]|>>?|<)|(--?[\w-]+=?)|(\s+)|([^\s"'|;&<>$]+)/g;
      let m;
      while ((m = re.exec(line))) {
        const t = esc(m[0]);
        if (m[1] && /^#/.test(m[0]) && (start || /\s$/.test(line.slice(0, m.index)))) out += `<span class="tk tk-com">${t}</span>`;
        else if (m[2]) { out += `<span class="tk tk-str">${t}</span>`; start = false; }
        else if (m[3]) { out += `<span class="tk tk-var">${t}</span>`; start = false; }
        else if (m[4]) { out += `<span class="tk tk-op">${t}</span>`; start = true; }
        else if (m[5]) { out += `<span class="tk tk-type">${t}</span>`; }
        else if (m[6]) out += t;
        else if (m[7]) {
          if (SH_KW.has(m[0])) { out += `<span class="tk tk-kw">${t}</span>`; start = !/^(for|case|function|export|local)$/.test(m[0]); }
          else if (start) { out += `<span class="tk tk-fn">${t}</span>`; start = false; }
          else out += t;
        }
      }
      return out;
    });
  }

  /* ---- markdown --------------------------------------------------------------------------- */
  function mdInline(s) {
    // tokens: code spans, links, bold, italic; everything else escaped
    const re = /(`[^`]+`)|(!?\[)([^\]]*)(\]\()([^)]*)(\))|(\*\*|__)(.+?)\7|(\*|_)([^*_\s][^*_]*?)\9(?![\w])|([\s\S])/g;
    let out = '', m;
    while ((m = re.exec(s))) {
      if (m[1]) out += `<span class="md md-code">${esc(m[1])}</span>`;
      else if (m[2]) out += `<span class="md md-punct">${esc(m[2])}</span><span class="md md-link">${esc(m[3])}</span><span class="md md-punct">${esc(m[4])}</span><span class="md md-url">${esc(m[5])}</span><span class="md md-punct">${esc(m[6])}</span>`;
      else if (m[7]) out += `<span class="md md-bold">${esc(m[7] + m[8] + m[7])}</span>`;
      else if (m[9]) out += `<span class="md md-italic">${esc(m[9] + m[10] + m[9])}</span>`;
      else out += esc(m[11]);
    }
    return out;
  }

  function highlightMarkdown(src) {
    const out = [];
    const lines = src.split('\n');
    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      const fence = line.match(/^(\s*)(```+|~~~+)\s*([\w+-]*)\s*$/);
      if (fence) {
        const lang = fence[3];
        out.push(`${fence[1]}<span class="md md-fence">${esc(fence[2])}</span>${lang ? `<span class="md md-fence-lang">${esc(lang)}</span>` : ''}`);
        const body = [];
        let j = i + 1;
        while (j < lines.length && !lines[j].trim().startsWith(fence[2])) body.push(lines[j++]);
        out.push(...highlight(body.join('\n'), lang));
        if (j < lines.length) out.push(`<span class="md md-fence">${esc(lines[j])}</span>`);
        i = j;
        continue;
      }
      let m;
      if ((m = line.match(/^(#{1,6})(\s.*)$/))) out.push(`<span class="md md-heading"><span class="md-heading-mark">${m[1]}</span>${esc(m[2])}</span>`);
      else if (/^\s*(-{3,}|\*{3,}|_{3,})\s*$/.test(line)) out.push(`<span class="md md-rule">${esc(line)}</span>`);
      else if ((m = line.match(/^(\s*>\s?)(.*)$/))) out.push(`<span class="md md-quote"><span class="md-quote-mark">${esc(m[1])}</span>${mdInline(m[2])}</span>`);
      else if (/^\s*\|/.test(line)) {
        const isRule = /^[\s|:-]+$/.test(line);
        out.push(line.split(/(\|)/).map((part) => (part === '|' ? '<span class="md md-pipe">|</span>' : isRule ? `<span class="md md-pipe">${esc(part)}</span>` : mdInline(part))).join(''));
      } else if ((m = line.match(/^(\s*)([-*+]|\d+\.)(\s+)(\[[ xX]\]\s+)?(.*)$/))) {
        out.push(`${m[1]}<span class="md md-list">${esc(m[2])}</span>${m[3]}${m[4] ? `<span class="md md-task">${esc(m[4])}</span>` : ''}${mdInline(m[5])}`);
      } else out.push(mdInline(line));
    }
    return out;
  }

  function highlight(src, lang) {
    lang = (lang || '').toLowerCase();
    if (lang === 'markdown') return highlightMarkdown(src);
    if (lang === 'sh') return highlightShell(src);
    return toLines(tokenize(src, lang));
  }

  window.PenumbraHighlight = { highlight };
})();
