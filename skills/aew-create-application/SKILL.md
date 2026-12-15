---
name: aew-create-application
description: "Build and run a new application from scratch or from an existing scaffold, including inside a larger repository. Use when asked to create an application. Skip for analysis alone, dev-flow setup, or adding a feature to an existing application."
---

# Create an application

Start with the need, audience, and constraints described in the conversation
and available materials. Deliver the agreed scope and instructions for
running the application locally.

## Goal and workspace

1. Identify who needs to do what and how they will recognize success. Define
   the scope of the first useful version, a meaningful failure case, and
   remaining requirements. Respect requests limited to a prototype or
   scaffold. For analysis or planning alone, respond in the agreed format
   without building anything.
2. Check the target directory, local instructions, profile, and existing
   files. In a repository, check Git status and follow project branching
   rules. Before running a generator, check what it will overwrite. Preserve
   the user's work. Local development can proceed even without a repository
   or profile.
3. Use existing decisions. Make reversible technical choices within scope.
   If a choice significantly affects the product, cost, or data storage,
   first check available sources. Ask only for a missing decision that
   belongs to the owner. Continue independent work.

## From the first feature to the full scope

4. Choose technologies that suit the requirements, environment, and
   maintenance needs. Define responsibilities, the data model, and whether
   data must persist across runs. Explain significant choices. Start with
   the simplest structure that lets you test a risky assumption.
5. Before adding a dependency, compare it with available tools and the
   standard library. Check version compatibility, maintenance costs, and
   configuration changes. Verify uncertain API usage in an official source
   for the selected version. Follow project conventions for packages and
   lockfiles. Before editing C#, read the
   [formatting rules](references/csharp-formatting.md) and apply them
   where the project has no rules of its own.
6. Set up a local run. Implement one useful action early, from user input
   to result. For example, in a register, add an entry and read it back.
   Verify the action, then complete every other requested feature. Provide
   a repeatable startup process, tests, and brief run instructions free
   of secrets. Identify stubs and prototype limitations.

## Acceptance and output

7. Run the application as documented. Verify success and failure through
   a real entry point, such as a CLI command, API request, or form. Test
   writes in an isolated environment with synthetic data. Check the effects
   of the previous attempt before retrying. When persistence is required,
   read the data back after a restart. Check the state after a failure.
8. For a graphical interface, use available patterns or user-provided
   materials. Make the primary action visible, label controls, order focus
   logically, and let users correct errors. Verify the application version
   and inspect the UI at target sizes. Test keyboard interaction, empty
   states, loading, long content, validation, errors, and resubmission as
   appropriate for the feature. If you cannot inspect the UI, report the
   missing acceptance check.
9. Review all changes, including new and generated files. Remove your own
   test artifacts. Report the outcome, startup and test commands, results,
   limitations, and outstanding decisions. Never claim success for checks
   you did not run.

Commit, push, and open a PR as authorized by the request or project rules.
Building an application alone gives no authority to adopt dev-flow, change
service settings, merge, or release. Explicit instructions take precedence
over this skill's guidance within the rules of the environment.
