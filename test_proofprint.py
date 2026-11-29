import unittest
from proofprint import fingerprint, compare

class ProofPrintTests(unittest.TestCase):
    def test_exact_bytes(self):
        self.assertEqual(fingerprint(b'abc'), 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')
        self.assertEqual(compare(b'abc', b'abc')['result'], 'EXACT_BYTES')
    def test_modified_text(self):
        a = b'def original():\n    return 123\n'
        b = b'def original():\n    return 124\n'
        r = compare(a,b)
        self.assertEqual(r['result'], 'DIFFERENT_BYTES')
        self.assertGreater(r['token_similarity'], 0)
        self.assertFalse(r['ownership_verified'])
        self.assertFalse(r['can_authorize'])
    def test_empty_and_invalid_text(self):
        self.assertIsNone(compare(b'', b'')['token_similarity'])
        self.assertIsNone(compare(b'\xff', b'\xfe')['token_similarity'])
    def test_no_contents_in_receipt(self):
        r = compare(b'private synthetic test phrase', b'another')
        self.assertNotIn('private synthetic test phrase', str(r))
    def test_size_limit(self):
        with self.assertRaises(ValueError): compare(b'x' * 1000001,b'x')
    def test_repeatable(self):
        self.assertEqual(compare(b'a b c',b'a b d'), compare(b'a b c',b'a b d'))

if __name__ == '__main__': unittest.main()
