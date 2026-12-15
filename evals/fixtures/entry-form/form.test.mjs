import assert from 'node:assert/strict';
import test from 'node:test';
import { submitForm } from './form.mjs';

test('the form displays the conflict and keeps the submitted code', async () => {
  const page = await submitForm('A17', async () => ({ status: 400 }));

  assert.match(page, /This code already exists\./);
  assert.match(page, /value="A17"/);
});
