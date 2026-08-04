from textnode import TextNode, TextType
from extract_things import extract_markdown_images, extract_markdown_links


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.texttype != TextType.PLAIN:
            new_nodes.append(node)
            continue

        text = node.text
        matches = extract_markdown_images(text)

        if not matches:
            new_nodes.append(node)
            continue

        remaining = text

        for alt, url in matches:
            markdown = f"![{alt}]({url})"

            before, after = remaining.split(markdown, 1)

            if before:
                new_nodes.append(TextNode(before, TextType.PLAIN))

            new_nodes.append(TextNode(alt, TextType.IMAGE, url))

            remaining = after

        if remaining:
            new_nodes.append(TextNode(remaining, TextType.PLAIN))

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.texttype != TextType.PLAIN:
            new_nodes.append(node)
            continue

        text = node.text
        matches = extract_markdown_links(text)

        if not matches:
            new_nodes.append(node)
            continue

        remaining = text

        for anchor, url in matches:
            markdown = f"[{anchor}]({url})"

            before, after = remaining.split(markdown, 1)

            if before:
                new_nodes.append(TextNode(before, TextType.PLAIN))

            new_nodes.append(TextNode(anchor, TextType.LINK, url))

            remaining = after

        if remaining:
            new_nodes.append(TextNode(remaining, TextType.PLAIN))

    return new_nodes
