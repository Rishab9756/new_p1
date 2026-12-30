# Contributing

Run python -m unittest -v from the project root. Pick a small problem and describe how to reproduce it. Include a minimal synthetic example, one failing case, one passing case and a short explanation of expected behavior. Keep checks offline and deterministic. Do not submit proprietary CAD, robot exports or private lab data.

## Starter issues

- Validate origin xyz and rpy when present. Accept three finite values, including zeros. Test both missing and malformed attributes.
- Detect mimic references to unknown joints. Include a valid parallel gripper example and an unknown target.
- Detect mimic cycles separately from physical link cycles. Test a pair and a self-reference.
- Add a Korean quick start. Verify the commands in PowerShell and retain diagnostic codes in English.
- Add an opt-in mesh existence check for local relative paths. Skip package URIs with a clear explanation and never fetch remote assets.
- Add a before/after JSON comparison that identifies changed joints by name even when XML order changes.

Explain any false positives in your PR. Maintainers should run the suite, check the scope and credit the contributor in release notes.
