from unittest import TestCase

import tree_sitter
import tree_sitter_po_orchard


class TestLanguage(TestCase):
    def test_can_load_grammar(self):
        try:
            tree_sitter.Language(tree_sitter_po_orchard.language())
        except Exception:
            self.fail("Error loading po grammar")
