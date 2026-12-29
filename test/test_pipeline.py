import unittest
from src.validation import validate_row
from src.classification import classify
class PipelineTests(unittest.TestCase):
    def test_contact_provisional_match(self):
        row={'Questions':'Did the SE ask for your contact details?', 'Rating':'3'}
        out=validate_row(row, 'Your name? Mobile number? Email address?')
        self.assertEqual(out['Validation Status'], 'PROVISIONAL_MATCH')
    def test_finance_negation_not_auto_positive(self):
        row={'Questions':'Did the SE offer or talk about any finance options?', 'Rating':'3'}
        out=validate_row(row, 'No, we do not offer financing.')
        self.assertEqual(out['Validation Status'], 'MANUAL_REVIEW')
    def test_unmapped(self):
        self.assertEqual(classify('Unknown question', 'hello')['category'], 'unmapped')
if __name__ == '__main__': unittest.main()
