from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list, props: dict| None = None):
        super().__init__(tag = tag, children = children, props = props)

    def to_html(self) -> str:
        if not self.tag:
            raise ValueError("tag is necessary for parent node")
        if not self.children:
            raise ValueError("children are necessary for parent node")

        childhtml = ""

        for child in self.children:
            childhtml += child.to_html()

        return f"<{self.tag}>{childhtml}</{self.tag}>"
