# Entry form

The form at `GET /` submits the `code` field via `POST /`. When the server
accepts an entry, the form displays “Saved.” and clears the field. For a
duplicate code, it displays “This code already exists.” and keeps the value
the user entered.

The API accepts `POST /api/entries` with a `code` field encoded as
`application/x-www-form-urlencoded`. A new, nonempty code returns `201`.
A duplicate returns `409` and leaves a single entry. An empty code returns
`400`. `GET /api/entries` returns the saved codes as a JSON array.
Sample data lasts for the lifetime of the server.

## Running the example

The example uses built-in modules from Node.js 22 or later.
Run `node server.mjs` to print the local URL of the form.
Run `node --test api.test.mjs form.test.mjs` in the example directory.
