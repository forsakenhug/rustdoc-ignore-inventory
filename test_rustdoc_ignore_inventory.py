import unittest
from rustdoc_ignore_inventory import inventory


class TestInventory(unittest.TestCase):
    def test_rustdoc_and_target(self):
        lines = ["/// ```ignore", "/// call()", "/// ```", "//! ~~~rust,ignore-x86_64",
                 "//! call()", "//! ~~~"]
        self.assertEqual(list(inventory(lines, True)), [(1, "ignore"), (4, "ignore-x86_64")])

    def test_no_run_and_foreign_examples(self):
        lines = ["```rust,no_run", "```", "```python,ignore", "```", "```text,ignore", "```"]
        self.assertEqual(list(inventory(lines, False)), [])

    def test_longer_outer_fence(self):
        lines = ["````text", "```rust,ignore", "```", "````", "```rust,ignore", "```"]
        self.assertEqual(list(inventory(lines, False)), [(5, "ignore")])

    def test_non_docs_do_not_join(self):
        lines = ["/// ```text", "fn x() {}", "//// ```ignore", "/// ```ignore", "/// ```"]
        self.assertEqual(list(inventory(lines, True)), [(4, "ignore")])

    def test_regular_markdown_fence(self):
        self.assertEqual(list(inventory(["   ~~~ignore,edition2021", "abc", "   ~~~"], False)),
                         [(1, "ignore")])


if __name__ == "__main__":
    unittest.main()
