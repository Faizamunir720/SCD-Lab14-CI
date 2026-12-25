# SCD Lab 14: CI and Docker
Use this folder as the root of a fresh repository. Include hidden .github/
and .dockerignore files. No credentials are needed.

## Local verification
python -m pip install -r requirements-dev.txt
python -m pytest -v tests

## GitHub Actions
1. Create a repository under Faizamunir720 (suggested: SCD-Lab14-CI).
2. Upload the contents of this folder, or git init/add/commit/push.
   Keep .github/workflows/ci.yml at the repository root path.
3. Open Actions > Python CI. Wait for a green run and save the run URL/screenshot.
4. Create a temporary branch. Copy ci/test_pipeline_demo.py into tests/.
   Commit and push; the missing LAB_DEMO_MODE causes a red run. Save its log.
5. Add an env mapping to the Run tests step: LAB_DEMO_MODE: "ci".
   Commit/push again and verify green. Remove the demonstration test afterward.
6. Do not merge the intentionally failing commit into your main branch.

## Docker
docker build -t scd-lab14 .
docker run --rm scd-lab14
docker run --rm --entrypoint id scd-lab14 -u
Expected: discounted price 180.00 and UID 10001 (not 0).
Docker must be installed/running; capture your own terminal evidence.

## Safety
Do not store secrets in the workflow, print environment secrets, or use
`continue-on-error: true` on the test gate. Tags have moving patch versions;
for production pin action SHA and Docker digest after verifying them.
