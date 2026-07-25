import unittest

from changeorder.core import generate_change_order


class ChangeOrderGenerationTests(unittest.TestCase):
    def test_new_work_is_drafted_as_pending_and_requires_price_schedule_and_approval(self):
        result = generate_change_order(
            original_scope="Install three pendant fixtures. Excluded: cabinet alteration.",
            client_request="Please add under cabinet lighting and make the pendants dimmable.",
            client_name="Maya Chen",
            project_name="Kitchen remodel",
            trade="electrical",
        )

        self.assertEqual(result.status, "DRAFT — NOT APPROVED")
        self.assertIn("under cabinet lighting", result.proposed_work.lower())
        self.assertIn("dimmable", result.proposed_work.lower())
        self.assertTrue(any("price" in item.lower() for item in result.missing_information))
        self.assertTrue(any("schedule" in item.lower() for item in result.missing_information))
        self.assertTrue(any("approval" in item.lower() for item in result.next_steps))

    def test_excluded_work_is_flagged_for_explicit_confirmation(self):
        result = generate_change_order(
            original_scope="Excluded: moving plumbing and cabinet alteration.",
            client_request="Move the outlet by the sink and alter the cabinet to fit it.",
            trade="electrical",
        )

        self.assertTrue(any("cabinet" in item.lower() for item in result.risks))
        self.assertTrue(any("plumbing" in item.lower() for item in result.risks))
        self.assertEqual(2, sum("Potential conflict" in item for item in result.risks))

    def test_output_never_invents_a_dollar_amount_or_commitment_date(self):
        result = generate_change_order(
            original_scope="Replace one light fixture.",
            client_request="Add dimmer switches in both rooms.",
        )

        rendered = result.render_markdown().lower()
        self.assertNotRegex(rendered, r"\$\s*\d")
        self.assertNotIn("completion date:", rendered)
        self.assertIn("to be confirmed", rendered)


if __name__ == "__main__":
    unittest.main()
