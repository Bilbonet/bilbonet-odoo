# TicketBAI OCA History

This Odoo 15 addon retains essential TicketBAI and BATUZ/LROE records for consultation
after the original OCA TicketBAI addons are uninstalled. It uses the original models and
tables and does not provide submission workflows.

## Data retention boundaries

- Install History before removing the source addons. Removing History can remove the
  retained models and records.
- `hooks.py` claims ownership of selected model and field metadata, selection values,
  LROE chapters, and the invoice-operation relation. Preserve this ownership and model
  registration order when changing the historical schema.
- POS order links are retained by `l10n_es_ticketbai_pos_oca_history`; coordinate
  ownership and installation order with that addon when changing the historical schema.
- Binary XML fields use attachments. Keep their original model, record, and field
  identities when changing retained data or access.
- `models/history_mixin.py` uses Odoo 15 registry internals to coexist with the source
  addons and define historical models after their removal. Reinstalling source addons
  while History is installed is unsupported.
- History views are under Accounting configuration; the parent menu restricts navigation
  to accounting managers. Record rules restrict records by company.

## Validation

After changing retention or registry behavior, verify installation before source addon
removal, uninstallation and registry reload on an isolated database, and compare
representative records, relations, statuses, and attachments. Follow workspace
authorization rules before database operations.

## Specifications

- Use the shared `odoo-sdd` skill to initialize or adapt the module's SDD method.
- Read specs/README.md, specs/module-contract.md and only the specifications
  relevant to the current task before implementing behavior.
- Keep functional requirements in specs/ and stable agent context in this file.
  Maintain specs as the current coherent agreement: rewrite affected sections
  after agreed changes and remove contradictions and discarded proposals.
  Avoid conversation transcripts, personal attribution and dated revision logs;
  retain minimal metadata and useful verification evidence with brief notes.
- Follow the approval and verification workflow documented in specs/README.md.
- During implementation and manual testing, apply requested minor adjustments
  that preserve agreed behavior without documenting each iteration or asking
  whether to add it to the spec. Resolve functional scope changes before the
  affected implementation. Before closing verification, follow
  `Revisión final de especificación e implementación` in specs/README.md for
  completeness, correctness and coherence. Report omissions, unagreed behavior
  and relevant regression risks; code inspection is not evidence of successful
  execution. Consolidate only necessary agreed changes and flag affected tests
  for rechecking, without another required document or approval stage.
- Read `Pruebas manuales y aprobación` before resuming or closing implementation.
  Distinguish passed checks from explicit user deferrals and unresolved cases.
  Follow specs/README.md for closing conditions, user conformity and reporting
  coverage left unverified. A reason for deferral is optional. Automated tests
  default to not requested and run only with applicable authorization.
- When asked to review adjustments, process the relevant spec's final
  `Ajustes pendientes` inbox according to specs/README.md. Integrate notes into
  requirements, open points or verification before removing them; preserve their
  actual approval, implementation and verification state. Resolved minor adjustments
  that preserve the agreement follow the README exception: report their resolution
  without adding requirements or an iteration log.
- Use the brief specification core for bounded changes and expand for material
  risk or uncertainty, as defined in specs/README.md. Reuse existing specs for
  maintenance; do not turn optional sections into a questionnaire.
- Before settling a proposal, follow `Análisis del ecosistema Odoo` in that README:
  inspect relevant flows, dependencies and extensions in the active version,
  challenge consequential cases and discuss material findings in the existing
  preparation. Record only useful findings in the spec, without an exhaustive
  audit, impact matrix or additional approval stage.
- Prefer the simplest maintainable solution that meets the agreement, reusing
  existing Odoo and module mechanisms. Before adding custom pieces or material
  complexity for further scenarios, explain the concrete gap, simpler option's
  limits and development/maintenance cost, and obtain the user's scope decision.
  Follow `Solución más sencilla y ampliaciones de alcance` in specs/README.md;
  preserve required security and data integrity and reuse prior scope decisions.
  Routine technical choices need no additional approval.
- Inspect relevant facts before asking and group consequential open questions.
  Discuss material decisions, functional assumptions and weaknesses before the
  first change draft. Explain consequences and recommend options; incorporate
  answers into the requirements. Retain open decisions only with an explicitly
  agreed deferral or requested partial draft; explain them before affected criteria
  and identify their implementation limits. Ask no artificial questions.
  Do not re-ask for requirements or approvals already provided for the same scope.
- Write criteria and manual checks briefly and naturally for a user familiar with
  the change: what must work, what to do and what to observe. Keep implementation
  detail in its technical sections. Explain CA/M references once and spell out
  each criterion reference; keep internal technical checks in their own plan.
- Write SDD prose in Spanish. Keep technical identifiers, paths, frontmatter
  keys and workflow status values unchanged; keep addon code and documentation
  in English.
