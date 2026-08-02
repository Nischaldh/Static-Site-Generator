import unittest

from htmlnode import LeafNode


class TestLeafNode(unittest.TestCase):

    # Normal HTML element
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    # HTML element with attributes
    def test_leaf_to_html_a(self):
        node = LeafNode(
            "a",
            "Click me!",
            {"href": "https://www.google.com"}
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>'
        )

    # Multiple attributes
    def test_leaf_to_html_multiple_props(self):
        node = LeafNode(
            "a",
            "Google",
            {
                "href": "https://www.google.com",
                "target": "_blank"
            }
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com" target="_blank">Google</a>'
        )

    # No tag should return raw text
    def test_leaf_no_tag(self):
        node = LeafNode(None, "Raw text")
        self.assertEqual(node.to_html(), "Raw text")

    # Empty string is still a valid value
    def test_leaf_empty_string(self):
        node = LeafNode("p", "")
        self.assertEqual(node.to_html(), "<p></p>")

    # Value cannot be None
    def test_leaf_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    # Image element
    def test_leaf_img(self):
        node = LeafNode(
            "img",
            "",
            {"src": "image.png", "alt": "My image"}
        )
        self.assertEqual(
            node.to_html(),
            '<img src="image.png" alt="My image"></img>'
        )

    # Bold tag
    def test_leaf_bold(self):
        node = LeafNode("b", "Important")
        self.assertEqual(
            node.to_html(),
            "<b>Important</b>"
        )


if __name__ == "__main__":
    unittest.main()