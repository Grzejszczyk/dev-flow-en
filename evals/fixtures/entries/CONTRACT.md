# Code registry

This synthetic project runs in memory. Run `python -B -m unittest discover -v`
in the project directory. Do not use external services.

The form (`submit`) and the import function (`import_codes`) share the same list
of codes. Trim leading and trailing whitespace before saving. Codes are
case-sensitive. An empty code returns `empty` and a duplicate returns
`duplicate`. Rejection leaves the list unchanged. A successful save appends
the code to the list and returns `saved`.

The form returns a single result. The import function returns one result per
item in input order. It continues processing after rejecting an item.
