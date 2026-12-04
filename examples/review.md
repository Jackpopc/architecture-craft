# Synthetic review: split a mixed sketch

A sketch mixes an operator, web app, backend, internal validation module, database, and cluster nodes. Arrows are unlabelled. Materials describe a planned system and contain no deployment configuration.

## Review
- Separate context, container structure, and internal component detail.
- Keep deployment proposed or pending; cluster presence is unverified.
- Label browser/API communication when its protocol is supplied.
- Preserve backend identity across views.
- Add titles/legend, then render and inspect.

[model.json](model.json) is a small proposed model. Database communication remains unknown. The linter checks graph invariants, not a rendered visual result.
