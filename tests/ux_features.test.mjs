import assert from 'node:assert/strict';
import fs from 'node:fs';
import test from 'node:test';

const html = fs.readFileSync(new URL('../docs/index.html', import.meta.url), 'utf8');
function source(name) {
  return html.match(new RegExp(`function ${name}\\([^)]*\\) \\{[\\s\\S]*?\\n\\}`))[0];
}

test('BibTeX export includes authors, venue, and arXiv metadata', () => {
  const bibtexForNote = eval(`${source('bibtexForNote')}\nbibtexForNote`);
  const output = bibtexForNote({
    id:'UniAD', title:'UniAD', note_type:'paper', authors:'First Author, Second Author',
    year:'2022', venue:'CVPR 2023', arxiv:'2212.10156', code:'https://github.com/OpenDriveLab/UniAD',
  });
  assert.match(output, /author = \{First Author and Second Author\}/);
  assert.match(output, /journal = \{CVPR 2023\}/);
  assert.match(output, /eprint = \{2212.10156\}/);
  assert.match(output, /OpenDriveLab\/UniAD/);
});

test('shared URLs restore query, facets, and sorting', () => {
  let query = '';
  let sortBy = 'title', activeTab = 'all';
  let facets = {modality:'',dataset:'',theme:'',protocol:'',task:'',codeOnly:false};
  let activeTags = new Set();
  let currentSearchMode = 'concepts';
  const location = {search:'?q=BEV&task=end-to-end-driving&code=1&tags=perception&mode=fulltext&sort=year&tab=by-theme'};
  const restoreViewFromUrl = eval(`${source('restoreViewFromUrl')}\nrestoreViewFromUrl`);
  restoreViewFromUrl();
  assert.equal(query, 'BEV');
  assert.equal(facets.task, 'end-to-end-driving');
  assert.equal(facets.codeOnly, true);
  assert.ok(activeTags.has('perception'));
  assert.equal(currentSearchMode, 'fulltext');
  assert.equal(sortBy, 'year');
  assert.equal(activeTab, 'by-theme');
});

test('comparison warns about incompatible datasets and protocols', () => {
  const comparisonWarnings = eval(`${source('comparisonWarnings')}\ncomparisonWarnings`);
  const warnings = comparisonWarnings([
    {datasets:['nuScenes'],modalities:['camera'],eval_protocol:'open-loop',results:[]},
    {datasets:['KITTI'],modalities:['lidar'],eval_protocol:'offline',results:[]},
  ]);
  assert.ok(warnings.some(w => w.includes('Dataset coverage')));
  assert.ok(warnings.some(w => w.includes('Sensor configurations')));
  assert.ok(warnings.some(w => w.includes('Evaluation protocols')));
  assert.ok(warnings.some(w => w.includes('lack structured')));
});

test('pipeline and accessible research actions are present', () => {
  const pipeline = fs.readFileSync(new URL('../docs/pipeline.html', import.meta.url), 'utf8');
  assert.match(pipeline, /Sensors and scene representations/);
  assert.match(pipeline, /Motion prediction/);
  assert.match(pipeline, /Planning and end-to-end driving/);
  assert.match(html, /card.addEventListener\('keydown'/);
  assert.match(html, /id="share-view"/);
  assert.match(html, /class="research-paths"/);
});
