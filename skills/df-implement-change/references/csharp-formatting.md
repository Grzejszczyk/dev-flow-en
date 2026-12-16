# C# formatting

Before editing, identify the rules that apply to the file in project
instructions (e.g. AGENTS.md) and configuration (e.g. .editorconfig).
Follow the project's rule for each issue it covers. Apply the following
defaults only to new or modified C# code where project rules leave a gap.

- Use Allman style. Put the opening brace of a type, constructor, method,
  or control flow block on its own line.
- Write constructor and method bodies as multiline blocks. Prefer blocks
  for properties and local functions too. Write each declaration and
  statement separately. A readable auto-property or a short lambda used
  by an API or LINQ can stay on one line.
- Leave a blank line between the group of `private readonly` fields and
  the constructor, and between successive constructors, methods, and properties.
- Format long call chains with one call per line and indent continuation
  lines. Remove trailing whitespace.
