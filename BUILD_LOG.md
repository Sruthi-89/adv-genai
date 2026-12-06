# BUILD LOG: adv-genai

One entry per build run, newest first. `PLAN.md` says what is planned and built.

## How the public parts reach GitHub

A build run writes every file into the local folder `E:\adv-genai`. It cannot push: a push from the build connection was tested on 6 December 2026 and GitHub access from it is read-only. Each entry below ends with the exact commands for Ajit to run in a terminal on the laptop. `instructor/` and `student-pack/` are ignored by Git and are never pushed.

---

## 2026-12-06 · Setup (no session built)

**Done**
- Added `PLAN.md` and `BUILD_LOG.md`. They replace `instructor\Course_Status_after_S13.docx`.
- Saved the build toolkit in `instructor\_build\` (local only): deck base, document builder, watermark script, and the S13 and S14 sources as worked examples. See `instructor\_build\TOOLKIT.md`.
- Created the daily scheduled task "adv-genai daily session build".

**State**
- 17 classes taught (S1 to S13 with S4b, S4c, S6a, S6b). Material ready and not yet taught: S8b, the checkpoint project, S14.
- Next to build: S17 and S18. S17 is taught on Wednesday 9 December 2026.

**Decisions to review**
- Build runs write the material directly and do not drive Session Studio.
- NJ2 and NJ3 are placed after S20 in the build order; the checkpoint brief is adjusted in the first run.
- Titles for S35 to S66 marked "to confirm" come from the September module plan.
- No backup of `instructor/` and `student-pack/` has been set up.

**To push** (run in a terminal in `E:\adv-genai`)

```powershell
git add PLAN.md BUILD_LOG.md
git commit -m "Add PLAN.md and BUILD_LOG.md"
git push
```
