# PHASE 10 — SHAN WINDOWS DESKTOP PACKAGING

Prepare SHAN for Windows installation.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md.

## Tasks

1. Configure the production Tauri build.
2. Package the Python backend as a managed sidecar or another suitable executable.
3. Configure backend startup and shutdown.
4. Configure production frontend-to-backend communication.
5. Store SQLite data in a persistent application data directory.
6. Configure secure credential storage.
7. Verify production environment settings.
8. Create a Windows installer.
9. Test clean installation.
10. Test application startup.
11. Test application shutdown.
12. Test application restart.
13. Test conversation and memory persistence.
14. Test API configuration after installation.

## Security
- Never bundle API keys in the installer.
- Do not expose credentials in frontend assets.
- Do not store secrets in Git.
- Use appropriate secure storage.
- Validate packaged paths and permissions.

## Documentation

Create:
- docs/INSTALLATION.md
- docs/USER_GUIDE.md
- docs/TROUBLESHOOTING.md

Update README.md and PROJECT_PROGRESS.md.

## Final verification

Report:
- Build output.
- Installer location.
- Installation instructions.
- Runtime requirements.
- Known limitations.
- Actual test results.

Do not claim production readiness if important tests remain unresolved.

Stop after Phase 10.