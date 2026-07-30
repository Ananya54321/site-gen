import unittest

from textnode import TextNode, TextType
from split_nodes_delimiter import split_nodes_delimiter


class TestSplitNodesDelimiter(unittest.TestCase):

    def test_single_bold(self):
        node = TextNode("This is **bold** text", TextType.PLAIN)

        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("This is ", TextType.PLAIN),
                TextNode("bold", TextType.BOLD),
                TextNode(" text", TextType.PLAIN),
            ],
        )

    def test_single_italic(self):
        node = TextNode("This is *italic* text", TextType.PLAIN)

        self.assertEqual(
            split_nodes_delimiter([node], "*", TextType.ITALIC),
            [
                TextNode("This is ", TextType.PLAIN),
                TextNode("italic", TextType.ITALIC),
                TextNode(" text", TextType.PLAIN),
            ],
        )

    def test_multiple_delimiters(self):
        node = TextNode("**one** **two**", TextType.PLAIN)

        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("one", TextType.BOLD),
                TextNode(" ", TextType.PLAIN),
                TextNode("two", TextType.BOLD),
            ],
        )

    def test_no_delimiter(self):
        node = TextNode("plain text", TextType.PLAIN)

        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("plain text", TextType.PLAIN),
            ],
        )

    def test_non_plain_node(self):
        node = TextNode("already bold", TextType.BOLD)

        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("already bold", TextType.BOLD),
            ],
        )

    def test_invalid_markdown(self):
        node = TextNode("This is **broken", TextType.PLAIN)

        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)


if __name__ == "__main__":
    unittest.main()
