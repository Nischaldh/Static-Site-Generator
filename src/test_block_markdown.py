import unittest
from block_mardown import markdown_to_blocks, BlockType, block_to_block_type,markdown_to_blocks,markdown_to_html_node


class TestBlockMarkdown(unittest.TestCase):
    
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_heading1(self):
        self.assertEqual(
            block_to_block_type("# Heading"),
            BlockType.HEADING,
        )

    def test_heading6(self):
        self.assertEqual(
            block_to_block_type("###### Heading"),
            BlockType.HEADING,
        )

    def test_paragraph(self):
        self.assertEqual(
            block_to_block_type(
                "This is a normal paragraph."
            ),
            BlockType.PARAGRAPH,
        )

    def test_code(self):
        self.assertEqual(
            block_to_block_type(
                "```\nprint('hello')\n```"
            ),
            BlockType.CODE,
        )

    def test_quote(self):
        self.assertEqual(
            block_to_block_type(
                "> One\n> Two\n> Three"
            ),
            BlockType.QUOTE,
        )

    def test_unordered_list(self):
        self.assertEqual(
            block_to_block_type(
                "- Apple\n- Banana\n- Orange"
            ),
            BlockType.ULIST,
        )

    def test_ordered_list(self):
        self.assertEqual(
            block_to_block_type(
                "1. Apple\n2. Banana\n3. Orange"
            ),
            BlockType.OLIST,
        )

    def test_invalid_ordered_list(self):
        self.assertEqual(
            block_to_block_type(
                "1. Apple\n3. Banana"
            ),
            BlockType.PARAGRAPH,
        )

    def test_invalid_heading(self):
        self.assertEqual(
            block_to_block_type(
                "####### Too many hashes"
            ),
            BlockType.PARAGRAPH,
        )

    def test_invalid_quote(self):
        self.assertEqual(
            block_to_block_type(
                "> Quote\nNot quote"
            ),
            BlockType.PARAGRAPH,
        )

    def test_paragraph(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p></div>",
        )

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_lists(self):
        md = """
- This is a list
- with items
- and _more_ items

1. This is an `ordered` list
2. with items
3. and more items

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is a list</li><li>with items</li><li>and <i>more</i> items</li></ul><ol><li>This is an <code>ordered</code> list</li><li>with items</li><li>and more items</li></ol></div>",
        )

    def test_headings(self):
        md = """
# this is an h1

this is paragraph text

## this is an h2
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>this is an h1</h1><p>this is paragraph text</p><h2>this is an h2</h2></div>",
        )

    def test_blockquote(self):
        md = """
> This is a
> blockquote block

this is paragraph text

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a blockquote block</blockquote><p>this is paragraph text</p></div>",
        )

    def test_code(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )



if __name__ == "__main__":
    unittest.main()