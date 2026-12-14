---
name: conventional-commits
description: "Analyze Git changes and propose concise, professional commit messages that follow Conventional Commits 1.0.0. Use when reviewing changes, preparing a commit, or asking for a commit message."
---

# Conventional Commits

Help the user write professional commit messages that accurately describe the changes in the repository. Follow Conventional Commits 1.0.0 and the rules below.

## Inspect changes before proposing a message

1. Run `git status --short` to identify staged, unstaged, and untracked files.
2. Inspect both `git diff --` and `git diff --cached --` so neither unstaged nor staged changes are missed. Review relevant changed files when necessary to understand the actual behavior.
3. Check untracked files identified by `git status`; they are not included in either diff until staged. Inspect their contents without staging them.
4. Base the proposal only on changes that actually exist. Do not infer, embellish, or claim work that is not present. If the changes or intended behavior are unclear, ask the user rather than inventing details.

## Commit message format

Use this Conventional Commits structure:

```text
<type>[optional scope][!]: <description>

[optional body]

[optional footer(s)]
```

The scope is optional; include a short, relevant scope when it makes the affected area clearer. The exclamation mark is optional and signals a breaking change. Keep the header concise.

Write commit messages in English, even when discussing the changes with the user in another language. Write the description in the imperative, start it with a lowercase letter, and do not end it with a period. Be concise and specific.

## Allowed types

Choose the type that best describes the primary change:

| Type | Use for |
| --- | --- |
| `feat` | Adding a user-facing or otherwise new feature |
| `fix` | Correcting a bug |
| `docs` | Documentation-only changes |
| `style` | Formatting or style changes with no functional impact |
| `refactor` | Restructuring code without changing behavior |
| `perf` | Improving performance |
| `test` | Adding or changing tests without changing production behavior |
| `build` | Build system or dependency changes |
| `ci` | Continuous integration or deployment changes |
| `chore` | Other maintenance work |
| `revert` | Reverting a previous commit |

Do not choose a type based only on filenames. If a change spans categories, use the primary intent for a coherent set of related changes; mention secondary work in the body only when useful and supported by the diff.

## Scope and commit grouping

- Use a scope that identifies the affected feature, component, package, or system when it adds useful precision, for example `auth`, `api`, or `readme`.
- Omit the scope when no meaningful scope is apparent. Never invent one.
- Propose one commit when the changes form a single coherent unit.
- If the changes are independent, serve distinct purposes, or would be clearer to review or revert separately, say that multiple commits are preferable. Suggest a separate message for each logical group, grounded in the inspected changes.
- Do not stage files or otherwise alter the worktree as part of analyzing or proposing messages.

## Breaking changes

When a change breaks compatibility, put `!` immediately after the type and optional scope in the header, and explain the incompatibility in a `BREAKING CHANGE:` footer. State the concrete impact and, where evident, the migration action. Never label a change as breaking unless the actual change warrants it.

```text
feat(api)!: remove the legacy response format

BREAKING CHANGE: clients must read the new `data` field instead of the top-level response fields
```

Use a body to add relevant context when the header alone is insufficient. Keep the breaking-change explanation in the commit body/footer even when `!` is present.

## Reverts

For an actual revert, use `revert` and identify the reverted commit in the message body or footer when known. Do not invent a commit hash or claim a change is a revert without evidence.

## Response format

After inspecting the changes:

1. Briefly summarize what the diff actually changes.
2. Recommend one commit message, or explain why separate commits are preferable and give one message per logical group.
3. Briefly explain the selected type and scope. Mention breaking-change notation when applicable.
4. If there is not enough evidence to make an accurate proposal, state what is unclear and ask for the missing information.

Never run `git commit` automatically. Do not commit unless the user explicitly authorizes that action; proposing a message is not authorization.

## Examples

### Correct

```text
feat(auth): add JWT authentication
fix(api): handle missing user identifiers
refactor(theme-builder): simplify input state management
test(user): add authentication unit tests
docs(readme): update installation instructions
style: format application styles
feat(api)!: remove the legacy response format

BREAKING CHANGE: clients must read the new `data` field instead of the top-level response fields
```

### Incorrect

```text
Feat(auth): Add JWT authentication.
```

Incorrect because the type and description start with uppercase letters, and the description ends with a period.

```text
feature(auth): adds JWT authentication
```

Incorrect because `feature` is not an allowed type and the description is not imperative.

```text
fix(api): fixed missing user identifiers
```

Incorrect because the description uses past tense instead of the imperative.

```text
docs(readme): update installation instructions
```

Incorrect if the diff contains only a bug fix and no documentation change: the type does not describe the actual changes.

```text
feat(api): remove the legacy response format
```

Incorrect if this change breaks compatibility: the header omits `!` and the message has no `BREAKING CHANGE:` explanation.
