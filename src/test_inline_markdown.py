import unittest

from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes


class TestInlineMarkdown(unittest.TestCase):

    def test_code(self):
        node = TextNode(
            "This is text with a `code block` word",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_delimiter([node], "`", TextType.CODE),
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_bold(self):
        node = TextNode(
            "This is **bold** text",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" text", TextType.TEXT),
            ],
        )

    def test_italic(self):
        node = TextNode(
            "This is _italic_ text",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_delimiter([node], "_", TextType.ITALIC),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" text", TextType.TEXT),
            ],
        )

    def test_multiple_code(self):
        node = TextNode(
            "`one` and `two`",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_delimiter([node], "`", TextType.CODE),
            [
                TextNode("one", TextType.CODE),
                TextNode(" and ", TextType.TEXT),
                TextNode("two", TextType.CODE),
            ],
        )

    def test_non_text_node(self):
        node = TextNode("already bold", TextType.BOLD)

        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("already bold", TextType.BOLD),
            ],
        )

    def test_no_delimiter(self):
        node = TextNode(
            "plain text",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_delimiter([node], "`", TextType.CODE),
            [
                TextNode("plain text", TextType.TEXT),
            ],
        )

    def test_invalid_markdown(self):
        node = TextNode(
            "This is `broken markdown",
            TextType.TEXT,
        )

        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "`", TextType.CODE)

    
    def test_extract_markdown_images(self):
        text = (
            "This is text with an "
            "![image](https://i.imgur.com/zjjcJKZ.png)"
        )

        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            extract_markdown_images(text),
        )

    def test_extract_multiple_images(self):
        text = (
            "![one](1.png)"
            " and "
            "![two](2.png)"
        )

        self.assertListEqual(
            [
                ("one", "1.png"),
                ("two", "2.png"),
            ],
            extract_markdown_images(text),
        )

    def test_extract_links(self):
        text = (
            "Visit "
            "[Boot.dev](https://boot.dev)"
            " and "
            "[Google](https://google.com)"
        )

        self.assertListEqual(
            [
                ("Boot.dev", "https://boot.dev"),
                ("Google", "https://google.com"),
            ],
            extract_markdown_links(text),
        )

    def test_no_images(self):
        self.assertEqual(
            [],
            extract_markdown_images("Hello world")
        )

    def test_no_links(self):
        self.assertEqual(
            [],
            extract_markdown_links("Hello world")
        )

    # ---------- Image Tests ----------

    def test_split_single_image(self):
        node = TextNode(
            "This is an ![image](image.png).",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("This is an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "image.png"),
                TextNode(".", TextType.TEXT),
            ],
        )

    def test_split_multiple_images(self):
        node = TextNode(
            "Before ![one](1.png) middle ![two](2.png) after",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("Before ", TextType.TEXT),
                TextNode("one", TextType.IMAGE, "1.png"),
                TextNode(" middle ", TextType.TEXT),
                TextNode("two", TextType.IMAGE, "2.png"),
                TextNode(" after", TextType.TEXT),
            ],
        )

    def test_image_at_start(self):
        node = TextNode(
            "![cat](cat.png) is cute",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" is cute", TextType.TEXT),
            ],
        )

    def test_image_at_end(self):
        node = TextNode(
            "Look at this ![cat](cat.png)",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("Look at this ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "cat.png"),
            ],
        )

    def test_only_image(self):
        node = TextNode(
            "![cat](cat.png)",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
            ],
        )

    def test_no_images(self):
        node = TextNode(
            "Just plain text",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("Just plain text", TextType.TEXT),
            ],
        )

    def test_non_text_image_node(self):
        node = TextNode(
            "already image",
            TextType.IMAGE,
            "image.png",
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                node,
            ],
        )

    # ---------- Link Tests ----------

    def test_split_single_link(self):
        node = TextNode(
            "Visit [Google](https://google.com) today.",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode(
                    "Google",
                    TextType.LINK,
                    "https://google.com",
                ),
                TextNode(" today.", TextType.TEXT),
            ],
        )

    def test_split_multiple_links(self):
        node = TextNode(
            "Go to [Google](google.com) and [Boot.dev](boot.dev)",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Go to ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "google.com"),
                TextNode(" and ", TextType.TEXT),
                TextNode("Boot.dev", TextType.LINK, "boot.dev"),
            ],
        )

    def test_link_at_start(self):
        node = TextNode(
            "[Google](google.com) is useful",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Google", TextType.LINK, "google.com"),
                TextNode(" is useful", TextType.TEXT),
            ],
        )

    def test_link_at_end(self):
        node = TextNode(
            "Search with [Google](google.com)",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Search with ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "google.com"),
            ],
        )

    def test_only_link(self):
        node = TextNode(
            "[Google](google.com)",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Google", TextType.LINK, "google.com"),
            ],
        )

    def test_no_links(self):
        node = TextNode(
            "Nothing here",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Nothing here", TextType.TEXT),
            ],
        )

    def test_non_text_link_node(self):
        node = TextNode(
            "Google",
            TextType.LINK,
            "google.com",
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                node,
            ],
        )

    def test_text_to_textnodes(self):
        text = (
            "This is **text** with an _italic_ word and a "
            "`code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg)"
            " and a "
            "[link](https://boot.dev)"
        )

        self.assertEqual(
            text_to_textnodes(text),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image",
                    TextType.IMAGE,
                    "https://i.imgur.com/fJRm4Vk.jpeg",
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode(
                    "link",
                    TextType.LINK,
                    "https://boot.dev",
                ),
            ],
    )

if __name__ == "__main__":
    unittest.main()