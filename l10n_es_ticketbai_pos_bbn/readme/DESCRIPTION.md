This module extends TicketBAI handling for point of sale invoices:

- Duplicate invoice responses with code 005 are marked as errors instead of sent.
  During installation, previously sent POS invoices with an error response are also
  marked as errors so they can be located and resent if needed.
- POS invoices in error can be cancelled and recreated after resolving the problem,
  or marked as sent or cancelled.
- A duplicate invoice can be renumbered by appending an **R**; the submission is then
  cancelled and recreated with the new number.
- The TicketBAI invoice form displays the invoice name and linked POS order.
