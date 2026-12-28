No extra configuration is needed for standard usage.

For a custom email template based on the `stock.picking` model, set its
`partner_to` field (Recipients/Partners, available in developer mode) to:

```jinja
{{ ','.join(map(str, object.partner_id.get_picking_mail_recipients().ids)) or object.partner_id.email and object.partner_id.id or object.partner_id.parent_id.id }}
```

The expression returns a comma-separated list of partner IDs, not email
addresses. It includes the marked delivery contact and marked contacts directly
under the delivery contact or its parent, without duplicates. If none are
marked, it uses the delivery contact if it has an email address, or its parent
otherwise. This fallback does not guarantee that the parent has an email.

Check the recipients in the email composer before sending. Existing or custom
templates may need to be updated separately; verify their `partner_to` field
after upgrading the module.
