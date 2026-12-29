// Dwell bench: vanilla JS, WAAPI motion, no build step. Static data layer.
(function () {
  'use strict';

  var state = { reports: [], current: null };

  function $(sel) { return document.querySelector(sel); }
  function $$(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }

  function el(name, attrs, children) {
    var node = document.createElement(name);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        if (k === 'class') node.className = attrs[k];
        else if (k === 'text') node.textContent = attrs[k];
        else if (k.startsWith('data-')) node.setAttribute(k, attrs[k]);
        else node[k] = attrs[k];
      });
    }
    (children || []).forEach(function (c) {
      if (typeof c === 'string') node.appendChild(document.createTextNode(c));
      else node.appendChild(c);
    });
    return node;
  }

  function loadBench() {
    return fetch('/data/bench.json', { cache: 'no-store' })
      .then(function (r) { if (!r.ok) throw new Error('bench data missing'); return r.json(); });
  }

  function loadReport(shareId) {
    return fetch('/data/report.json', { cache: 'no-store' })
      .then(function (r) { if (!r.ok) throw new Error('report missing'); return r.json(); });
  }

  function loadFinding(fid) {
    return fetch('/data/findings/' + fid + '.json', { cache: 'no-store' })
      .then(function (r) { if (!r.ok) throw new Error('finding missing'); return r.json(); });
  }

  function addSampleCard(li, finding) {
    li.appendChild(el('div', { class: 'finding ' + finding.verdict },
      [el('small', { text: finding.kind }), el('div', { text: finding.measured_value })]));
  }

  function renderFindings(findings) {
    var list = $('#findings-list');
    var badge = $('#rail-badge');
    list.innerHTML = '';
    badge.textContent = findings ? findings.length : 0;
    if (!findings || findings.length === 0) {
      list.appendChild(el('li', { class: 'empty', text: 'No findings yet.' }));
      return;
    }
    findings.forEach(function (f) {
      var li = el('li', {
        'data-finding': f.finding_id,
        'aria-label': 'Finding ' + f.finding_id + ', ' + f.verdict,
        onclick: function () { selectFinding(f.finding_id); }
      });
      addSampleCard(li, f);
      list.appendChild(li);
    });
  }

  function selectFinding(id) {
    if (!state.current) return;
    var item = state.current.findings.find(function (f) { return f.finding_id === id; });
    if (!item) return;
    var chip = $('#hero-status');
    chip.className = 'status-chip ' + item.verdict;
    chip.textContent = item.verdict + ' · ' + item.kind;
  }

  function showScreen(name) {
    ['home', 'bench', 'report'].forEach(function (s) {
      $('#' + s).hidden = s !== name;
    });
  }

  function refreshBench() {
    loadBench().then(function (reports) {
      state.reports = reports || [];
      var all = [];
      state.reports.forEach(function (r) {
        if (r && r.findings) all = all.concat(r.findings);
      });
      state.current = { findings: all };
      renderFindings(all);
      showScreen('bench');
    }).catch(function () {
      renderFindings([]);
      showScreen('bench');
    });
  }

  function newCheck() {
    // Deployed static build: the live agent runs on the host, so refreshing
    // the bench re-reads the labelled sample report.
    refreshBench();
  }

  function popstate() {
    var path = window.location.pathname;
    if (path === '/bench') { refreshBench(); }
    else if (path.indexOf('/report/') === 0) { openReport(path.slice(8)); }
    else { showScreen('home'); }
  }

  function goBack() { history.back(); }

  function openReport(id) {
    loadReport(id).then(function (report) {
      var c = $('#report-content');
      c.innerHTML = '';
      var h = el('h3', { text: report.film ? report.film.name : 'Report' });
      var s = report.summary || { counts: {} };
      var p = el('p', { text: 'Verdicts: ' + JSON.stringify(s.counts) });
      c.appendChild(h); c.appendChild(p);
      (report.findings || []).forEach(function (f) {
        c.appendChild(el('div', { class: 'finding ' + f.verdict },
          [el('div', { text: f.verdict.toUpperCase() + ' · ' + f.kind }),
           el('div', { text: f.measured_value + ' (required ' + f.required_value + ')' }),
           el('small', { text: f.fix_text })]));
      });
      showScreen('report');
    }).catch(function () { showScreen('bench'); });
  }

  function wireScrubber(heroFrames) {
    var input = $('.hero-scrubber input');
    if (!input || !heroFrames || heroFrames.length === 0) return;
    input.max = heroFrames.length - 1;
    input.addEventListener('input', function () {
      var f = heroFrames[Number(input.value)];
      if (f) {
        var v = $('#hero-video');
        v.src = f.src;
        v.load();
      }
    });
  }

  window.__dwell = {
    refreshBench: refreshBench,
    newCheck: newCheck,
    selectFinding: selectFinding,
    goBack: goBack,
    showScreen: showScreen,
    openReport: openReport,
    wireScrubber: wireScrubber,
    renderFindings: renderFindings
  };

  window.addEventListener('popstate', popstate);
  window.addEventListener('DOMContentLoaded', function () {
    var path = window.location.pathname;
    if (path === '/bench' || path === '/') {
      showScreen('bench');
      refreshBench();
    } else if (path.indexOf('/report/') === 0) {
      openReport(path.slice(8));
    } else {
      showScreen('home');
    }
  });
})();
