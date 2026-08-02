import unittest

from htmlnode import ParentNode, LeafNode


class TestParentNode(unittest.TestCase):

    def test_single_child(self):
        node = ParentNode(
            "p",
            [
                LeafNode(None, "Hello World")
            ]
        )

        self.assertEqual(
            node.to_html(),
            "<p>Hello World</p>"
        )

    def test_multiple_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold"),
                LeafNode(None, " Normal "),
                LeafNode("i", "Italic")
            ]
        )

        self.assertEqual(
            node.to_html(),
            "<p><b>Bold</b> Normal <i>Italic</i></p>"
        )

    def test_nested_parent(self):
        node = ParentNode(
            "div",
            [
                ParentNode(
                    "p",
                    [
                        LeafNode(None, "Nested Text")
                    ]
                )
            ]
        )

        self.assertEqual(
            node.to_html(),
            "<div><p>Nested Text</p></div>"
        )

    def test_parent_with_props(self):
        node = ParentNode(
            "div",
            [
                LeafNode(None, "Content")
            ],
            {
                "class": "container"
            }
        )

        self.assertEqual(
            node.to_html(),
            '<div class="container">Content</div>'
        )

    def test_missing_tag(self):
        node = ParentNode(
            None,
            [
                LeafNode(None, "Hello")
            ]
        )

        with self.assertRaises(ValueError):
            node.to_html()

    def test_missing_children(self):
        node = ParentNode("p", None)

        with self.assertRaises(ValueError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()