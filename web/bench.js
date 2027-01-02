// Dwell bench: vanilla JS, no build step. Full bench, share, history, setup.
(function () {
  'use strict';

  var state = {
    report: null,
    findings: [],
    selected: null,
    crop: '16:9',
    shareMode: false,
    history: [],
    conversation: {},
    ownerToken: null
  };

  function $(sel) { return document.querySelector(sel); }
  function $$(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }

  function el(name, attrs, children) {
    var node = document.createElement(name);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        if (k === 'class') node.className = attrs[k];
        else if (k === 'text') node.textContent = attrs[k];
        else if (k === 'html') node.innerHTML = attrs[k];
        else if (k.indexOf('on') === 0 && typeof attrs[k] === 'function') node.addEventListener(k.slice(2), attrs[k]);
        else if (k === 'dataset') { Object.keys(attrs[k]).forEach(function (d) { node.dataset[d] = attrs[k][d]; }); }
        else node.setAttribute(k, attrs[k]);
      });
    }
    (children || []).forEach(function (c) {
      if (c === null || c === undefined) return;
      node.appendChild(typeof c === 'string' ? document.createTextNode(c) : c);
    });
    return node;
  }

  function getJSON(url) {
    return fetch(url, { cache: 'no-store' }).then(function (r) {
      if (!r.ok) throw new Error('request failed: ' + url);
      return r.json();
    });
  }

  // ---------- helpers ----------

  function fmtTime(seconds) {
    var s = Math.max(0, Number(seconds) || 0);
    var m = Math.floor(s / 60);
    var r = (s - m * 60).toFixed(1);
    if (r.length < 4) r = '0' + r;
    return (m < 10 ? '0' + m : m) + ':' + r;
  }

  function verdictForCard(card) {
    var dwell = Number(card.dwell_seconds) || 0;
    var req = Number(card.required_seconds) || 0;
    if (req <= 0) return 'pass';
    if (dwell >= req) return 'pass';
    if (dwell >= req * 0.8) return 'caution';
    return 'fail';
  }

  function worstVerdict(findings) {
    var order = { fail: 3, caution: 2, uncertain: 1, pass: 0 };
    var worst = 'pass';
    (findings || []).forEach(function (f) {
      if ((order[f.verdict] || 0) > (order[worst] || 0)) worst = f.verdict;
    });
    return worst;
  }

  function verdictWord(v) {
    if (v === 'fail') return 'Fail';
    if (v === 'caution') return 'Caution';
    if (v === 'uncertain') return 'Uncertain';
    return 'Pass';
  }

  function chip(v, extra) {
    var glyph = v === 'fail' ? '\u2716' : v === 'caution' ? '\u26A0' : v === 'uncertain' ? '?' : '\u2713';
    return el('span', { class: 'status-chip ' + v, text: glyph + ' ' + verdictWord(v) + (extra ? ' ' + extra : '') });
  }

  function cardFor(id) {
    if (!state.report) return null;
    return (state.report.cards || []).filter(function (c) { return c.card_id === id; })[0] || null;
  }

  function findingFor(id) {
    return state.findings.filter(function (f) { return f.finding_id === id; })[0] || null;
  }

  function frameFor(card) {
    if (!card) return '';
    return '/sample/frames/cards/' + card.card_id + '.jpg';
  }

  function sortFindings(list) {
    var order = { fail: 0, caution: 1, uncertain: 2, pass: 3 };
    function rank(v) { return Object.prototype.hasOwnProperty.call(order, v) ? order[v] : 9; }
    return list.slice().sort(function (a, b) {
      var d = rank(a.verdict) - rank(b.verdict);
      if (d !== 0) return d;
      return String(a.finding_id).localeCompare(String(b.finding_id));
    });
  }

  // ---------- routing ----------

  function showScreen(name) {
    $$('.screen').forEach(function (s) {
      var on = s.id === name;
      s.hidden = !on;
      s.classList.toggle('active', on);
    });
    window.scrollTo(0, 0);
  }

  function currentRoute() {
    return window.location.pathname.replace(/\/+$/, '') || '/';
  }

  function route() {
    var path = currentRoute();
    var params = new URLSearchParams(window.location.search);
    if (params.get('owner')) {
      state.ownerToken = params.get('owner');
      try { localStorage.setItem('dwell_owner', state.ownerToken); } catch (e) {}
    }
    updateOwnerButton();
    if (path === '/bench') { openBench(); }
    else if (path.indexOf('/report/') === 0) { openBench(path.split('/').filter(Boolean)); }
    else if (path.indexOf('/r/') === 0) { state.shareMode = true; openBench(path.split('/').filter(Boolean)); }
    else if (path.indexOf('/share/') === 0) { state.shareMode = true; openBench(path.split('/').filter(Boolean)); }
    else if (path === '/history') { openHistory(); }
    else if (path === '/setup') { openSetup(); }
    else { openLanding(); }
  }

  function updateOwnerButton() {
    var btn = $('#owner-btn');
    if (btn) btn.classList.toggle('hidden', !state.ownerToken);
  }

  // ---------- landing ----------

  function openLanding() {
    showScreen('home');
    getJSON('/data/report.json').then(function (report) {
      state.report = report;
      wireHero(report);
    }).catch(function () {});
  }

  function wireHero(report) {
    var frames = report.hero_frames || [];
    var img = $('#hero-img');
    var range = $('#hero-scrub');
    var readout = $('#hero-readout');
    var small = $('#hero-readout-small');
    if (!img || !range || frames.length === 0) return;

    var cards = report.cards || [];
    var findings = report.findings || [];

    function renderAt(i) {
      i = Math.max(0, Math.min(frames.length - 1, i));
      var f = frames[i];
      img.src = f.src;
      img.alt = 'Labelled sample film frame at ' + fmtTime(f.t);
      range.value = i;
      var t = Number(f.t) || 0;
      var card = cards.filter(function (c) {
        return t >= (c.first_seen_seconds || 0) - 0.05 && t <= (c.last_seen_seconds || 0) + 0.05;
      })[0];
      if (!card) {
        readout.textContent = 'No text card at ' + fmtTime(t) + '.';
        small.textContent = 'Labelled sample.';
        return;
      }
      var cardFindings = findings.filter(function (fd) { return fd.card_id === card.card_id; });
      var v = worstVerdict(cardFindings.length ? cardFindings : []);
      var num = (card.card_id || '').split('-').pop();
      readout.textContent = 'Card ' + num + '. Dwell ' + Number(card.dwell_seconds).toFixed(1) + 's. Required ' + Number(card.required_seconds).toFixed(1) + 's. ' + verdictWord(v) + '.';
      var detail = 'Labelled sample. Contrast ' + Number(card.contrast_min).toFixed(1) + ':1. OCR ' + Number(card.ocr_confidence).toFixed(0) + '%.';
      if (!card.crop_survival['9:16'] || !card.crop_survival['1:1'] || !card.crop_survival['4:5']) {
        detail += ' Crop: cut off.';
      }
      small.textContent = detail;
    }

    range.max = String(frames.length - 1);
    range.addEventListener('input', function () { renderAt(Number(range.value)); });
    var prev = $('#hero-prev'), next = $('#hero-next');
    if (prev) prev.addEventListener('click', function () { renderAt(Number(range.value) - 1); });
    if (next) next.addEventListener('click', function () { renderAt(Number(range.value) + 1); });
    renderAt(0);
  }

  // ---------- bench ----------

  function openBench(parts) {
    showScreen('bench');
    var reportId = 'sample';
    var findingId = null;
    if (parts && parts[0] === 'report' && parts[1]) reportId = parts[1];
    if (parts && parts[0] === 'r' && parts[1]) { reportId = parts[1]; state.shareMode = true; }
    if (parts && parts[0] === 'share' && parts[1]) { reportId = parts[1]; state.shareMode = true; }
    if (parts && parts[3]) findingId = parts[3];

    getJSON('/data/report.json').then(function (report) {
      if (reportId !== 'sample' && report.share_id !== reportId) {
        renderBenchError('Report not found. ' + reportId);
        return;
      }
      state.report = report;
      state.findings = sortFindings(report.findings || []);
      renderBench();
      if (findingId && findingFor(findingId)) {
        selectFinding(findingId, true);
      } else {
        var firstId = state.findings.length ? state.findings[0].finding_id : null;
        if (firstId) selectFinding(firstId, true);
      }
      wireBenchControls();
    }).catch(function () {
      renderBenchError('Report could not be loaded. The sample data is missing.');
    });
  }

  function renderBenchError(message) {
    var rail = $('#findings-list');
    if (rail) {
      rail.innerHTML = '';
      rail.appendChild(el('li', { class: 'empty', text: message }));
    }
  }

  function renderBench() {
    var r = state.report;
    var film = r.film || {};
    $('#bench-film-name').textContent = film.name || 'Sample film';
    var counts = (r.summary || {}).counts || {};
    $('#bench-summary').textContent =
      'Labelled sample. Pass ' + (counts.pass || 0) +
      ', caution ' + (counts.caution || 0) +
      ', fail ' + (counts.fail || 0) +
      ', uncertain ' + (counts.uncertain || 0) + '.';
    $('#rail-badge').textContent = String(state.findings.length);

    var list = $('#findings-list');
    list.innerHTML = '';
    if (!state.findings.length) {
      list.appendChild(el('li', { class: 'empty', text: 'No findings yet.' }));
    } else {
      state.findings.forEach(function (f) {
        var card = cardFor(f.card_id) || {};
        var button = el('button', {
          class: 'finding-row',
          type: 'button',
          'data-finding': f.finding_id,
          onclick: function (ev) { ev.stopPropagation(); selectFinding(f.finding_id); }
        }, [
          el('span', { class: 'fr-time', text: fmtTime(card.first_seen_seconds) }),
          el('span', {}, [
            el('span', { class: 'fr-label', text: (card.text || f.card_id) + ' \u00b7 ' + f.kind }),
            el('span', { class: 'fr-fix', text: f.measured_value + ' of ' + f.required_value })
          ]),
          el('span', { class: 'fr-verdict', text: verdictWord(f.verdict) })
        ]);
        list.appendChild(el('li', {}, [button]));
      });
    }

    renderReel();

    if (state.shareMode) {
      $('#btn-share').classList.add('hidden');
      $('#btn-recheck').classList.add('hidden');
      $('#btn-revoke').classList.add('hidden');
    } else {
      $('#btn-share').classList.remove('hidden');
      if (state.ownerToken) {
        $('#btn-revoke').classList.remove('hidden');
      }
    }
  }

  function renderReel() {
    var track = $('#reel-track');
    if (!track) return;
    var frames = (state.report && state.report.hero_frames) || [];
    track.innerHTML = '';
    frames.forEach(function (f, i) {
      var b = el('button', {
        class: 'reel-frame', type: 'button',
        'data-index': String(i),
        'aria-label': 'Frame at ' + fmtTime(f.t),
        onclick: function () { jumpToTime(Number(f.t)); }
      }, [el('img', { src: f.src, alt: '' })]);
      track.appendChild(b);
    });
  }

  function markReel(time) {
    var frames = (state.report && state.report.hero_frames) || [];
    var best = 0, bestD = Infinity;
    frames.forEach(function (f, i) {
      var d = Math.abs(Number(f.t) - time);
      if (d < bestD) { bestD = d; best = i; }
    });
    $$('#reel-track .reel-frame').forEach(function (b, i) {
      b.setAttribute('aria-current', i === best ? 'true' : 'false');
    });
  }

  function jumpToTime(time) {
    if (!state.report) return;
    var cards = state.report.cards || [];
    var card = cards.filter(function (c) {
      return time >= (c.first_seen_seconds || 0) - 0.05 && time <= (c.last_seen_seconds || 0) + 0.05;
    })[0];
    markReel(time);
    if (!card) return;
    var cf = state.findings.filter(function (f) { return f.card_id === card.card_id; });
    if (cf.length) selectFinding(cf[0].finding_id);
  }

  function selectFinding(id, silent) {
    var f = findingFor(id);
    if (!f) return;
    state.selected = f;
    var card = cardFor(f.card_id) || {};
    $('#bench-frame').src = frameFor(card);
    $('#bench-frame').alt = 'Frame for card: ' + (card.text || f.card_id);
    renderReadout(f, card);
    $$('#findings-list .finding-row').forEach(function (row) {
      row.setAttribute('aria-current', row.getAttribute('data-finding') === id ? 'true' : 'false');
    });
    markReel(Number(card.first_seen_seconds) || 0);
    renderConversationFor(f);
    if (!silent) {
      var base = state.shareMode ? '/r/' + (state.report.share_id || 'sample') : '/report/' + (state.report.share_id || 'sample');
      try { history.replaceState({}, '', base + '/f/' + id); } catch (e) {}
    }
  }

  function renderReadout(f, card) {
    var line = '';
    if (f.kind === 'dwell') {
      if (f.verdict === 'fail') {
        line = 'Fail. Card at ' + fmtTime(card.first_seen_seconds) + ' shows for ' + f.measured_value + '. It needs ' + f.required_value + '. ' + f.fix_text;
      } else if (f.verdict === 'caution') {
        line = 'Caution. Card at ' + fmtTime(card.first_seen_seconds) + ' is close. It shows for ' + f.measured_value + ' and needs ' + f.required_value + '.';
      } else if (f.verdict === 'uncertain') {
        line = 'Uncertain. Dwell could not read this card with confidence. The frame is shown so you can judge it yourself.';
      } else {
        line = 'Pass. Every card in this film meets its reading time.';
      }
    } else if (f.kind === 'crop') {
      line = 'Crop. ' + f.fix_text + ' Measured: ' + f.measured_value + '.';
    } else if (f.kind === 'contrast') {
      line = 'Contrast. ' + f.fix_text;
    } else {
      line = f.fix_text || '';
    }
    $('#bench-readout').textContent = line;
    $('#bench-readout-small').textContent =
      'Card text: "' + (card.text || '') + '". Words ' + (card.word_count || 0) +
      '. Dwell ' + Number(card.dwell_seconds || 0).toFixed(1) + 's, required ' +
      Number(card.required_seconds || 0).toFixed(1) + 's. OCR ' +
      Number(card.ocr_confidence || 0).toFixed(0) + '%.';
  }

  function renderCropOverlay(ratio) {
    state.crop = ratio;
    var overlay = $('#crop-overlay');
    if (!overlay) return;
    overlay.setAttribute('data-ratio', ratio);
    overlay.innerHTML =
      '<div class="crop-box crop-9x16"></div>' +
      '<div class="crop-box crop-1x1"></div>' +
      '<div class="crop-box crop-4x5"></div>';
    $$('.crop-tabs [role="tab"]').forEach(function (tab) {
      var on = tab.getAttribute('data-ratio') === ratio;
      tab.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    var f = state.selected;
    var small = $('#bench-readout-small');
    if (f && small) {
      var card = cardFor(f.card_id);
      if (card && ratio !== '16:9') {
        var nav = (state.report && state.report.film) ? ' crop' : ' crop';
        var survives = card.crop_survival && card.crop_survival[ratio];
        var note = survives ? 'Text survives in ' + ratio + nav + '.' : 'Cut off in ' + ratio + '. This line sits outside the vertical crop.';
        small.textContent = note;
      }
    }
  }

  function wireBenchControls() {
    $$('.crop-tabs [role="tab"]').forEach(function (tab) {
      if (tab.getAttribute('data-wired')) return;
      tab.setAttribute('data-wired', '1');
      tab.addEventListener('click', function () { renderCropOverlay(tab.getAttribute('data-ratio')); });
      tab.addEventListener('keydown', function (e) {
        var tabs = $$('.crop-tabs [role="tab"]');
        var i = tabs.indexOf(tab);
        if (e.key === 'ArrowRight') { tabs[(i + 1) % tabs.length].focus(); e.preventDefault(); }
        if (e.key === 'ArrowLeft') { tabs[(i - 1 + tabs.length) % tabs.length].focus(); e.preventDefault(); }
      });
    });
    renderCropOverlay(state.crop || '16:9');

    var prev = $('#reel-prev'), next = $('#reel-next');
    if (prev && !prev.getAttribute('data-wired')) {
      prev.setAttribute('data-wired', '1');
      prev.addEventListener('click', function () { stepReel(-1); });
    }
    if (next && !next.getAttribute('data-wired')) {
      next.setAttribute('data-wired', '1');
      next.addEventListener('click', function () { stepReel(1); });
    }

    wireShare();
    wireRecheck();
    wireRevoke();
    wireConversationForm();
  }

  function stepReel(dir) {
    var frames = (state.report && state.report.hero_frames) || [];
    if (!frames.length) return;
    var current = 0;
    $$('#reel-track .reel-frame').forEach(function (b, i) {
      if (b.getAttribute('aria-current') === 'true') current = i;
    });
    var i = Math.max(0, Math.min(frames.length - 1, current + dir));
    jumpToTime(Number(frames[i].t));
  }

  function wireShare() {
    var btn = $('#btn-share');
    if (!btn || btn.getAttribute('data-wired')) return;
    btn.setAttribute('data-wired', '1');
    btn.disabled = false;
    btn.addEventListener('click', function () {
      var id = (state.report && state.report.share_id) || 'sample';
      var fid = state.selected ? state.selected.finding_id : '';
      var url = window.location.origin + '/r/' + id + (fid ? '/f/' + fid : '');
      function done() {
        btn.textContent = 'Link copied';
        setTimeout(function () { btn.textContent = 'Share link'; }, 1800);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done).catch(function () { prompt('Share link', url); });
      } else {
        prompt('Share link', url);
      }
    });
  }

  function wireRecheck() {
    var btn = $('#btn-recheck');
    if (!btn || btn.getAttribute('data-wired')) return;
    btn.setAttribute('data-wired', '1');
    btn.disabled = false;
    btn.addEventListener('click', function () {
      var film = (state.report && state.report.film && state.report.film.name) || 'this film';
      if (window.confirm('Re-check ' + film + '? This runs a new analysis and the current report becomes dated in history.')) {
        btn.textContent = 'Analysing...';
        btn.disabled = true;
        fetch('/checks', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ film_name: film }) })
          .then(function (r) { if (!r.ok) throw new Error('failed'); return r.json(); })
          .then(function (data) {
            btn.textContent = 'Re-check';
            btn.disabled = false;
            window.alert((data && data.message) || 'Analysis queued.');
          })
          .catch(function () {
            btn.textContent = 'Re-check';
            btn.disabled = false;
            window.alert('Could not start a re-check. The connector is unavailable right now.');
          });
      }
    });
  }

  function wireRevoke() {
    var btn = $('#btn-revoke');
    if (!btn || btn.getAttribute('data-wired')) return;
    btn.setAttribute('data-wired', '1');
    btn.addEventListener('click', function () {
      var id = (state.report && state.report.share_id) || 'sample';
      if (!state.ownerToken) {
        window.alert('Owner token required to revoke a share. Open /?owner=<token>.');
        return;
      }
      if (!window.confirm('Revoke the share link /r/' + id + '? It will stop working immediately.')) return;
      var q = '?owner=' + encodeURIComponent(state.ownerToken);
      fetch('/api/share/' + encodeURIComponent(id) + '/revoke' + q, { method: 'POST' })
        .then(function (r) { if (!r.ok) throw new Error('failed ' + r.status); return r.json(); })
        .then(function () {
          btn.textContent = 'Share revoked';
          btn.disabled = true;
          window.alert('Share /r/' + id + ' is revoked. The link now returns 410 Gone.');
        })
        .catch(function () {
          window.alert('Could not revoke the share. Check your owner token and try again.');
        });
    });
  }

  // ---------- conversation ----------

  function renderConversationFor(f) {
    var box = $('#conversation-messages');
    var status = $('#conversation-status');
    var send = $('#conversation-send');
    if (!box) return;
    var card = cardFor(f.card_id) || {};
    var key = f.finding_id;
    var thread = state.conversation[key] || [];
    state.conversation[key] = thread;
    box.innerHTML = '';
    if (!thread.length) {
      box.appendChild(el('p', { class: 'conv-unavailable',
        text: 'Ask why this card ' + (f.verdict === 'fail' ? 'failed' : f.verdict) + '. Answers cite the measured values: ' +
          f.measured_value + ' of ' + f.required_value + ' required. Verdict stays ' + verdictWord(f.verdict) + '.' }));
    }
    thread.forEach(function (m) {
      box.appendChild(el('div', { class: 'conv-msg ' + m.role, text: m.text }));
    });
    if (send) send.disabled = !f;
    if (status) status.textContent = 'Finding: ' + f.finding_id;
  }

  function wireConversationForm() {
    var form = $('#conversation-form');
    if (!form || form.getAttribute('data-wired')) return;
    form.setAttribute('data-wired', '1');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!state.selected) return;
      var input = $('#conversation-input');
      var q = (input.value || '').trim();
      if (!q) return;
      var f = state.selected;
      var thread = state.conversation[f.finding_id] || [];
      thread.push({ role: 'user', text: q });
      state.conversation[f.finding_id] = thread;
      input.value = '';
      var box = $('#conversation-messages');
      box.appendChild(el('div', { class: 'conv-msg user', text: q }));
      var pending = el('div', { class: 'conv-msg assistant', text: 'Thinking about ' + f.finding_id + '...' });
      box.appendChild(pending);
      postConversation(f, q, thread).then(function (answer) {
        pending.textContent = answer;
        thread.push({ role: 'assistant', text: answer });
      }).catch(function () {
        pending.className = 'conv-msg assistant conv-unavailable';
        pending.textContent = 'Conversation is unavailable right now. Every measurement above still stands.';
      });
    });
  }

  function postConversation(f, question, thread) {
    return fetch('/api/conversation', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        finding_id: f.finding_id,
        question: question,
        history: (thread || []).slice(-6).map(function (m) { return { role: m.role, text: m.text }; })
      })
    }).then(function (r) {
      if (r.status === 503) return r.json().then(function (d) { return Promise.reject(d); });
      if (!r.ok) throw new Error('conversation failed');
      return r.json();
    }).then(function (data) {
      if (!data || !data.answer) throw new Error('no answer');
      return data.answer;
    });
  }

  // ---------- history ----------

  function openHistory() {
    showScreen('history');
    var list = $('#history-list');
    if (!list) return;
    getJSON('/data/history.json').then(function (entries) {
      state.history = entries || [];
      renderHistory();
    }).catch(function () {
      list.innerHTML = '<p class="empty">Checks could not be loaded. Retry from here.</p>';
    });
    var sel = $('#history-filter');
    if (sel && !sel.getAttribute('data-wired')) {
      sel.setAttribute('data-wired', '1');
      sel.addEventListener('change', renderHistory);
    }
    var back = $('#btn-history-back');
    if (back && !back.getAttribute('data-wired')) {
      back.setAttribute('data-wired', '1');
      back.addEventListener('click', function () { history.back(); });
    }
  }

  function renderHistory() {
    var list = $('#history-list');
    var sel = $('#history-filter');
    var filter = sel ? sel.value : 'all';
    var entries = state.history.filter(function (e) {
      if (filter === 'all') return true;
      var c = e.verdict_counts || {};
      return (c[filter] || 0) > 0;
    });
    list.innerHTML = '';
    if (!entries.length) {
      list.appendChild(el('p', { class: 'empty', text: filter === 'all'
        ? 'No checks yet. Drop a film in your Box folder and the first report will land here.'
        : 'No checks match this filter.' }));
      return;
    }
    entries.forEach(function (e) {
      var c = e.verdict_counts || {};
      var row = el('button', {
        class: 'history-row', type: 'button',
        onclick: function () { window.location.href = '/report/' + e.check_id; }
      }, [
        el('span', {}, [
          el('span', { class: 'hr-film', text: e.film_name || e.check_id }),
          el('span', { class: 'hr-counts', text: ' Pass ' + (c.pass || 0) + ' \u00b7 Caution ' + (c.caution || 0) + ' \u00b7 Fail ' + (c.fail || 0) + (e.sample ? ' \u00b7 Labelled sample' : '') })
        ]),
        el('span', { class: 'hr-counts', text: e.finished_at || 'not dated' })
      ]);
      list.appendChild(row);
    });
  }

  // ---------- setup ----------

  function openSetup() {
    showScreen('setup');
    getJSON('/data/setup.json').then(function (setup) {
      renderSetup(setup);
    }).catch(function () {
      var note = $('#setup-note');
      if (note) note.textContent = 'Setup state could not be loaded. Retry from here.';
    });
    var back = $('#btn-setup-back');
    if (back && !back.getAttribute('data-wired')) {
      back.setAttribute('data-wired', '1');
      back.addEventListener('click', function () { history.back(); });
    }
  }

  function renderSetup(setup) {
    var steps = ['connect-box', 'choose-folder', 'drop-test-film', 'first-report'];
    var labels = ['Connect Box.', 'Choose the watched folder.', 'Drop a test film.', 'Your first report.'];
    var current = Math.max(0, steps.indexOf(setup.step || 'connect-box'));
    var box = $('#setup-progress');
    box.innerHTML = '';
    labels.forEach(function (label, i) {
      box.appendChild(el('div', {
        class: 'step ' + (i < current ? 'done' : i === current ? 'current' : 'todo'),
        text: label
      }));
    });
    var note = $('#setup-note');
    if (note) note.textContent = setup.note || '';
    var conns = setup.connectors || {};
    var boxConn = $('#setup-connectors');
    if (boxConn) {
      boxConn.innerHTML = '';
      Object.keys(conns).forEach(function (name) {
        boxConn.appendChild(el('span', {
          class: 'connector ' + (conns[name] ? 'on' : 'off'),
          text: name + ': ' + (conns[name] ? 'connected' : 'not connected')
        }));
      });
      if (setup.box_folder_id) {
        boxConn.appendChild(el('span', { class: 'connector on', text: 'folder: ' + setup.box_folder_id }));
      }
    }
    var btns = {
      'btn-setup-connect': current === 0,
      'btn-setup-drop': current === 2,
      'btn-setup-first': current === 3
    };
    Object.keys(btns).forEach(function (id) {
      var b = $('#' + id);
      if (b) b.classList.toggle('hidden', !btns[id]);
    });
  }

  // ---------- boot ----------

  window.addEventListener('popstate', route);
  window.addEventListener('DOMContentLoaded', route);

  window.__dwell = {
    route: route,
    selectFinding: selectFinding,
    showScreen: showScreen,
    openBench: openBench,
    openLanding: openLanding,
    openHistory: openHistory,
    openSetup: openSetup
  };
})();
