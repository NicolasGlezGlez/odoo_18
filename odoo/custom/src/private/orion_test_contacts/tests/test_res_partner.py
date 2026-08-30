from odoo.tests.common import TransactionCase


class TestResPartner(TransactionCase):
    def test_orion_note_is_stored_and_retrieved(self):
        note = "Orion contact note"
        partner = self.env["res.partner"].create(
            {
                "name": "Orion Test Contact",
                "orion_note": note,
            }
        )

        partner.invalidate_recordset(["orion_note"])

        self.assertEqual(partner.orion_note, note)
