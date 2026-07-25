# Operating manual

## The deal
`main` is the clean baseline. I will not merge into it, push it, publish it, spend money, or contact customers without explicit approval. Product work happens in a named worktree branch.

## Undo
- Discard uncommitted work in a worktree: `git undo`
- Uncommit but keep files: `git uncommit`
- Delete this experiment: from the main repository run `git worktree remove --force ../changeorder-ai-mvp` then `git branch -D exp/change-order-mvp`
- Recover a commit after a reset: `git reflog`

## Autonomy allowed
I can create/edit/test local files, create worktrees, and commit local work in the experiment branch.

## Never without explicit approval
Merge into main, push remotely, publish, sign up, send outreach, pay for services, use payment details, or delete files outside this repository.
