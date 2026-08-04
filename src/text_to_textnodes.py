from textnode import TextNode, TextType
from extract_things import extract_markdown_links, extract_markdown_images
from split_nodes import split_nodes_link, split_nodes_image
from split_nodes_delimiter import split_nodes_delimiter


def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.PLAIN)]

    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)

    return nodes


