import assert from 'node:assert/strict';
import fs from 'node:fs';
import test from 'node:test';

const html = fs.readFileSync(new URL('../docs/leaderboard.html', import.meta.url), 'utf8');
const source = html.match(/function sortLeaderboardRows\(list\) \{[\s\S]*?\n    \}/)[0];
const sortLeaderboardRows = eval(`${source}\nsortLeaderboardRows`);

test('leaderboard sorts higher-is-better and lower-is-better metrics', () => {
  const higher = [
    {value: 0.4, direction: 'higher'},
    {value: 0.6, direction: 'higher'},
    {value: 0.5, direction: 'higher'},
  ];
  const lower = [
    {value: 1.2, direction: 'lower'},
    {value: 0.7, direction: 'lower'},
    {value: 1.0, direction: 'lower'},
  ];
  assert.deepEqual(sortLeaderboardRows(higher).map(r => r.value), [0.6, 0.5, 0.4]);
  assert.deepEqual(sortLeaderboardRows(lower).map(r => r.value), [0.7, 1.0, 1.2]);
});

test('leaderboard refuses mixed ranking directions', () => {
  assert.throws(
    () => sortLeaderboardRows([
      {value: 0.4, direction: 'higher'},
      {value: 0.7, direction: 'lower'},
    ]),
    /Mixed ranking directions/,
  );
});

test('leaderboard exposes unit and evidence controls', () => {
  assert.match(html, /id="f-unit"/);
  assert.match(html, /class="evidence-details"/);
  assert.match(html, /class="copy-evidence"/);
  assert.match(html, /class="mobile-nav"/);
  assert.match(html, /Expand Evidence for the source quotation/);
});
