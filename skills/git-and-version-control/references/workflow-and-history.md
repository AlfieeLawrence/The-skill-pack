# Git Workflow and History Reference

Use these checks after `SKILL.md` has established branch protection, publication state, and authorization.

## Commit and pull-request checklist

- Confirm the intended base branch from repository policy, not from a guess.
- One commit does one logical thing. Separate a refactor from a behavior change when both are present.
- The commit message explains intent. Avoid messages such as "fix", "update", or "misc".
- Inspect the staged diff before commit. Search it for secret-like filenames and values; report matches by path only.
- Keep the topic branch current enough that the pull request remains reviewable.
- Separate generated artifacts, lockfile-only bumps, and behavior changes when the repository already does so.
- A pull request description states the outcome, risk, rollback, and how the change was verified. It does not claim checks that were not run.
- Do not push to the default branch, merge, or delete a shared branch unless the user requested that action.
- For parallel work on two branches, prefer a second worktree over switching a dirty working tree.

## Merge, rebase, and update decisions

| Situation | Preferred action |
|---|---|
| Local commits not pushed | Rebase or amend is acceptable if it keeps the series reviewable |
| Feature branch already shared with collaborators | Merge the integration branch in; avoid rebase unless everyone agrees |
| Default branch or release tag already consumed by an environment | Do not rewrite; add a revert or a forward fix |
| Need a linear history on an unpublished branch | Rebase, then push only with authorization if the remote already has the old commits |
| Environment drift (staging behind production, or the reverse) | Identify the commit each environment runs; promote through Git rather than file copy |

## Conflict resolution

1. List conflicted paths and read both versions plus the common ancestor when available.
2. Decide the intended combined behavior, including tests and migrations that both sides touched.
3. Remove every conflict marker. Search the tree for leftover markers before committing.
4. If the conflict is in generated files, regenerate from source when the repository documents that path; do not hand-merge opaque generated output unless that is the project convention.

## Safe undo

- Unpublished local commit with a mistake: amend or reset is acceptable.
- Published commit that must be undone: `git revert`, then a normal pull request.
- Accidental commit of a secret: stop further pushes, report the path and secret type without printing the value, and wait for authorization before any history rewrite or credential rotation.
- `git push --force` or `--force-with-lease` on a shared branch requires explicit scoped authorization naming the branch.

## Releases and environment sync

- Tag the release commit. Treat the tag as the source of truth for what consumers or environments should run.
- If the project uses semantic versions, a breaking consumer change is a major bump even when the diff is small.
- Write the changelog entry in the same change, grouped by user impact. A changelog is not a dump of commit subjects.
- Treat Git as the source of truth for what should be deployed. Record the commit SHA or tag for each environment in the handoff.
- Do not "fix production" by editing files on a server and leaving Git behind.
- Cherry-pick only when a full merge would include unrelated work; note the original commit in the new message.
- After a hotfix on a release branch, merge or cherry-pick the same fix back to the integration branch so environments do not diverge.
