export function renderForm(code = '', message = '') {
  const value = code.replaceAll('&', '&amp;').replaceAll('"', '&quot;')
    .replaceAll('<', '&lt;').replaceAll('>', '&gt;');

  return `<!doctype html>
<html lang="en"><meta charset="utf-8"><title>Entries</title>
<form method="post" action="/">
  <label>Code <input name="code" value="${value}" required></label>
  <button>Save</button>
</form>
<p role="status">${message}</p></html>`;
}

export async function submitForm(code, createEntry) {
  const response = await createEntry(code);
  if (response.status === 201) return renderForm('', 'Saved.');
  if (response.status === 400) return renderForm(code, 'This code already exists.');
  return renderForm(code, 'Could not save the entry.');
}
