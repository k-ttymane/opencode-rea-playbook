import { test } from 'node:test';
import assert from 'node:assert/strict';
import { processSequentially } from './queue.mjs';

test('empty input', async () => {
  assert.deepEqual(await processSequentially([], async x => x), []);
});
test('waits and preserves sequential processing', async () => {
  const events = [];
  const result = await processSequentially([1, 2], async x => {
    events.push(`start:${x}`);
    await Promise.resolve();
    events.push(`end:${x}`);
    return x * 2;
  });
  assert.deepEqual(result, [2, 4]);
  assert.deepEqual(events, ['start:1', 'end:1', 'start:2', 'end:2']);
});
