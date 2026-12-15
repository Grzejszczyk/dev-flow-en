---
name: aew-plan-change
description: "Prepare an implementation plan based on the conversation, analysis, and agreed requirements. Use when the user asks for a plan or accepts an offer to prepare one."
---

# Plan implementation

1. Gather the agreements from the conversation, any available analysis, and
   project sources. You can plan without a separate analysis document.
   Briefly describe the expected outcome, boundaries, and acceptance criteria.
   Preserve earlier decisions.
2. If different interpretations would change the outcome or sequence of work,
   check the available sources first. When the choice belongs to the user,
   ask a specific question. Illustrate it with an example if possible.
   Recommend an answer and briefly explain why. Wait for the decision before
   settling the part of the plan that depends on it. Distinguish proposals
   from accepted decisions.

   For example, when adding a required field, ask “What should happen when
   someone opens an old entry that lacks this value? I suggest allowing them
   to read it and requiring the value when they save, because we don't know
   the historical value.”

3. Order the steps by dependency. For each step, specify the scope, expected
   result, and how to verify it. Map checks to acceptance criteria. Include
   data migration or recovery when the change requires it.
4. By default, save the plan as a Markdown file in the repository. Use the
   path agreed in the conversation or choose a name that suits the topic and
   project conventions. If the analysis and plan share a document, add a
   section and preserve earlier agreements. Tell the user where you saved
   the plan. For a chat-only request, give the full plan in your reply
   without writing a file.

For a planning-only request, finish by delivering the plan. Proceed to
implementation when the user has included it in the request.
