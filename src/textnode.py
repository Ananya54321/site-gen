from enum import Enum
from leafnode import LeafNode


class TextType(Enum):
    PLAIN = "plain"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

class TextNode:
    def __init__(self, text: str, texttype: TextType, url: str | None = None):
        self.text = text
        self.texttype = texttype
        self.url = url

    def __eq__(self, other: TextNode):
        if self.text == other.text and self.texttype == other.texttype and self.url == other.url:
            return True
        else:
            return False

    def __repr__(self):
        return f"TextNode({self.text}, {self.texttype.value}, {self.url})"


def text_node_to_html_node(tnode: TextNode) -> LeafNode:
    if tnode.texttype not in TextType:
        raise Exception("invalid text type")

    if tnode.texttype == TextType.PLAIN:
        return LeafNode(tag=None, value = tnode.text)

    if tnode.texttype == TextType.BOLD:
        return LeafNode(tag="b", value = tnode.text)

    if tnode.texttype == TextType.ITALIC:
        return LeafNode(tag = "i", value = tnode.text)

    if tnode.texttype == TextType.CODE:
        return LeafNode(tag = "code", value = tnode.text)

    if tnode.texttype == TextType.LINK:
        return LeafNode(tag="a", value=tnode.text, props={"href":tnode.url})

    if tnode.texttype == TextType.IMAGE:
        return LeafNode(tag="img", value="", props={"src":tnode.url, "alt": tnode.text})













    
    
    
