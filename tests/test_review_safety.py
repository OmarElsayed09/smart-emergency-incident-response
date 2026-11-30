import unittest
from types import SimpleNamespace
from unittest.mock import patch

from evidence_verifier import evidence_verifier
from safety_checker import safety_checker

from action_plan_agent import action_plan_agent
from human_approval_agent import human_approval_agent


class ReviewSafetyTests(unittest.TestCase):
    def test_approval_requires_both_checks(self):
        for safety, evidence, expected in [(True, True, True), (False, True, False), (True, False, False), (None, True, False)]:
            with self.subTest(safety=safety, evidence=evidence):
                result = human_approval_agent({'approval_status': 'approved', 'safety_ok': safety, 'evidence_check_ok': evidence})
                self.assertEqual(result['approval_granted'], expected)

    def test_evidence_verifier_rejects_string_false_and_provider_failure(self):
        model = SimpleNamespace(invoke=lambda prompt: SimpleNamespace(content='{"evidence_check_ok": "false"}'))
        with patch('evidence_verifier.get_llm', return_value=model):
            self.assertFalse(evidence_verifier({'procedures_found': True})['evidence_check_ok'])
        with patch('evidence_verifier.get_llm', side_effect=RuntimeError('offline')):
            self.assertFalse(evidence_verifier({'procedures_found': True})['evidence_check_ok'])

    def test_missing_procedures_cannot_pass_evidence_review(self):
        with patch('evidence_verifier.get_llm') as model:
            result = evidence_verifier({'procedures_found': False})
        self.assertFalse(result['evidence_check_ok'])
        model.assert_not_called()

    def test_safety_review_fails_closed_for_ambiguous_or_missing_model(self):
        for output in ('uncertain', '', 'unsafe: missing resources', 'safe but unsafe without resources'):
            model = SimpleNamespace(invoke=lambda prompt: SimpleNamespace(content=output))
            with self.subTest(output=output), patch('safety_checker.get_llm', return_value=model):
                self.assertFalse(safety_checker({'resources': {}, 'trace': []})['safety_ok'])
        with patch('safety_checker.get_llm', side_effect=RuntimeError('offline')):
            self.assertFalse(safety_checker({'resources': {}, 'trace': []})['safety_ok'])

    def test_action_plan_fails_closed_even_with_inconsistent_state(self):
        result = action_plan_agent({'approval_granted': True, 'safety_ok': False, 'evidence_check_ok': True})
        self.assertIn('no authorization for emergency dispatch', result['action_plan'])
        result = action_plan_agent({'approval_granted': True, 'safety_ok': True, 'evidence_check_ok': True})
        self.assertIn('SIMULATION REVIEW APPROVED', result['action_plan'])


if __name__ == '__main__':
    unittest.main()
