No extra configuration is needed for standard usage.

For a custom email template, set its `partner_to` field (Recipients/Partners,
available in developer mode) to the expression for its model and role.

For sales templates based on `sale.order`:

```jinja
{{ ','.join(map(str, object.partner_id.mail_addresses_sale.ids)) or object.partner_id.id }}
```

For invoice templates based on `account.move`:

```jinja
{{ ','.join(map(str, object.partner_id.mail_addresses_invoice.ids)) or object.partner_id.id }}
```

The expression returns a comma-separated list of partner IDs, not email
addresses. It selects the contacts directly under the document's partner that
are marked for the corresponding role. If none are marked, it uses the
document's partner instead; this fallback does not guarantee that the partner
has an email address. The document's partner is not automatically included when
marked contacts are found.

These expressions are also applied to the standard sales quotation, sales
confirmation, and invoice templates. Existing or custom templates may need to
be updated separately. Check the recipients in the email composer before
sending.
