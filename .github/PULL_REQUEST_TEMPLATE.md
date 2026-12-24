## Summary

<!-- Briefly describe what this PR changes and why. -->

## Related Issue

<!-- Link any related issue, e.g. Closes #12 -->

## Checklist

- [ ] Changes stay minimal and follow `AGENTS.md` / `INTENT.md`
- [ ] Code uses `bun` only (no `npm`/`yarn` lockfiles) and passes `moon run :check` & `moon run :build`
- [ ] No heavy raw media (`sources/`, `apps/web/public/media/`, `*.epub`, `.psd`, `.mp4`) or secrets are committed
- [ ] If R2 URL resolution changed, verified `PUBLIC_MEDIA_BASE_URL=https://media.nogoo9.xyz moon run :build --force` emits zero `/media/` leaks
- [ ] If `.github/workflows/` changed, third-party actions are pinned to full commit SHAs with least-privilege `permissions`
- [ ] Code contributions are MIT-compatible and contain no unauthorized third-party copyrighted art/text (see `LICENSING.md`)
- [ ] Commits are signed off (`git commit -s`) where possible
