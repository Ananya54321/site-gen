from parentnode import ParentNode
from textnode import TextNode, TextType, text_node_to_html_node
from markdown_to_blocks import markdown_to_blocks
from block import block_to_block_type, BlockType
from text_to_textnodes import text_to_textnodes


def text_to_children(text):
    return [text_node_to_html_node(node) for node in text_to_textnodes(text)]


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        block_type = block_to_block_type(block)

        # Paragraph
        if block_type == BlockType.PARAGRAPH:
            text = " ".join(block.split("\n"))
            children.append(
                ParentNode("p", text_to_children(text))
            )

        # Heading
        elif block_type == BlockType.HEADING:
            level = 0
            while block[level] == "#":
                level += 1
            text = block[level + 1 :]
            children.append(
                ParentNode(f"h{level}", text_to_children(text))
            )

        # Quote
        elif block_type == BlockType.QUOTE:
            lines = [line.lstrip(">").lstrip() for line in block.split("\n")]
            text = " ".join(lines)
            children.append(
                ParentNode("blockquote", text_to_children(text))
            )

        # Unordered list
        elif block_type == BlockType.UNORDERED_LIST:
            items = []
            for line in block.split("\n"):
                items.append(
                    ParentNode("li", text_to_children(line[2:]))
                )
            children.append(ParentNode("ul", items))

        # Ordered list
        elif block_type == BlockType.ORDERED_LIST:
            items = []
            for line in block.split("\n"):
                _, text = line.split(". ", 1)
                items.append(
                    ParentNode("li", text_to_children(text))
                )
            children.append(ParentNode("ol", items))

        # Code block
        elif block_type == BlockType.CODE:
            lines = block.split("\n")
            code_text = "\n".join(lines[1:-1]) + "\n"

            code_node = text_node_to_html_node(
                TextNode(code_text, TextType.CODE)
            )

            children.append(
                ParentNode("pre", [code_node])
            )

    return ParentNode("div", children)
