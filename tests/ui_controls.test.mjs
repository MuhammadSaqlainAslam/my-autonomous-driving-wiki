import assert from 'node:assert/strict';
import fs from 'node:fs';
import test from 'node:test';

const html = fs.readFileSync(new URL('../docs/index.html', import.meta.url), 'utf8');

function source(name, signature) {
  return html.match(new RegExp(`function ${name}\\(${signature}\\) \\{[\\s\\S]*?\\n\\}`))[0];
}

test('wiki update dates use readable local calendar dates', () => {
  const formatWikiDate = eval(`${source('formatWikiDate', 'value')}\nformatWikiDate`);
  assert.equal(formatWikiDate('2026-12-23'), '23 Dec 2026');
  assert.equal(formatWikiDate('2026-12-23T14:25:25'), '23 Dec 2026');
  assert.equal(formatWikiDate(''), 'Unavailable');
});

test('search mode labels use live paper and note counts', () => {
  const notes = [
    {arxiv: '1234.5678'},
    {arxiv: ''},
    {arxiv: '2345.6789'},
  ];
  const buttons = ['papers', 'concepts', 'fulltext'].map(mode => ({
    dataset: {mode}, textContent: '',
  }));
  const document = {querySelectorAll: () => buttons};
  const isPaper = note => Boolean(note.arxiv);
  const updateSearchModeLabels = eval(`${source('updateSearchModeLabels', '')}\nupdateSearchModeLabels`);
  updateSearchModeLabels();
  assert.deepEqual(buttons.map(button => button.textContent), [
    'Papers (2)', 'All notes (3)', 'Full text (3)',
  ]);
});

test('reset view clears UI state without erasing reading history', () => {
  let query = 'delta', sortBy = 'year', activeTab = 'timeline';
  let progressFilter = 'done', ceQuery = 'perception', ceSelectedId = 'UniAD';
  let ceIncludeUncited = true, searchHighlightMode = true, currentSearchMode = 'fulltext';
  let facets = {modality: 'lidar', dataset: 'nuScenes', theme: 'perception', protocol: 'open-loop', task: 'x', codeOnly: true};
  const activeTags = new Set(['perception']);
  const compareSet = new Set(['UniAD']);
  const readProgress = {UniAD: 'done'};
  const searchEl = {value: 'delta'};
  const document = {querySelectorAll: () => []};
  let rendered = 0;
  function clearCardHighlighting() {}
  function updateSearchClearBtn() {}
  function closePanel() {}
  function setSearchMode(mode) { currentSearchMode = mode; }
  function renderCompareTray() {}
  function render() { rendered++; }
  const resetView = eval(`${source('resetView', '')}\nresetView`);
  resetView();

  assert.equal(query, '');
  assert.equal(sortBy, 'title');
  assert.equal(activeTab, 'all');
  assert.equal(progressFilter, 'all');
  assert.equal(ceQuery, '');
  assert.equal(ceSelectedId, null);
  assert.equal(ceIncludeUncited, false);
  assert.equal(currentSearchMode, 'concepts');
  assert.equal(searchEl.value, '');
  assert.equal(activeTags.size, 0);
  assert.deepEqual(facets, {modality: '', dataset: '', theme: '', protocol: '', task: '', codeOnly: false});
  assert.equal(compareSet.size, 0);
  assert.equal(searchHighlightMode, false);
  assert.equal(readProgress.UniAD, 'done');
  assert.ok(rendered >= 1);
});

test('Citation Explorer can include uncited papers', () => {
  const notes = [
    {id: 'cited', title: 'Cited', citation_count: 10, arxiv: '1234.0001'},
    {id: 'new', title: 'New', citation_count: 0, arxiv: '1234.0002'},
  ];
  let ceIncludeUncited = false, ceQuery = '', ceSelectedId = null;
  const listSizes = [];
  const listeners = {};
  const ceLeft = {innerHTML: ''};
  const input = () => ({
    value: '', style: {}, classList: {toggle() {}}, focus() {},
    addEventListener(type, fn) { listeners[type] = fn; },
  });
  const elements = {
    'ce-search-input': input(),
    'ce-search-clear-btn': input(),
    'ce-include-uncited': input(),
  };
  const document = {getElementById: id => elements[id]};
  const escAttr = value => String(value);
  const isPaper = note => Boolean(note.arxiv);
  function buildCeList(list) { listSizes.push(list.length); }
  const renderCeLeft = eval(`${source('renderCeLeft', '')}\nrenderCeLeft`);
  renderCeLeft();
  assert.deepEqual(listSizes, [1]);

  elements['ce-include-uncited'].checked = true;
  listeners.change({target: elements['ce-include-uncited']});
  assert.deepEqual(listSizes, [1, 2]);
  assert.match(ceLeft.innerHTML, /All paper notes, including papers without citation data/);
});

test('driving facets combine with AND semantics', () => {
  let facets = {modality: '', dataset: '', theme: '', protocol: '', task: '', codeOnly: false};
  const matchesFacets = eval(`${source('matchesFacets', 'n')}\nmatchesFacets`);
  const uniad = {modalities: ['camera'], datasets: ['nuScenes'], theme: 'end-to-end-driving',
    task: 'planning', eval_protocol: 'open-loop', code: 'https://github.com/OpenDriveLab/UniAD'};
  const pp = {modalities: ['lidar'], datasets: ['nuScenes'], theme: 'perception', task: 'det', code: ''};
  assert.ok(matchesFacets(uniad) && matchesFacets(pp));
  facets = {...facets, dataset: 'nuScenes', modality: 'camera'};
  assert.ok(matchesFacets(uniad));
  assert.ok(!matchesFacets(pp));
  facets = {...facets, modality: '', codeOnly: true};
  assert.ok(matchesFacets(uniad));
  assert.ok(!matchesFacets(pp));
  facets = {...facets, codeOnly: false, protocol: 'closed-loop'};
  assert.ok(!matchesFacets(uniad));
});
