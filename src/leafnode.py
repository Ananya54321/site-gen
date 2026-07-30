from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict | None = None):
        super().__init__(tag = tag, value = value, props = props)

    def to_html(self) -> str:
        if not self.value:
            raise ValueError("all leaf nodes must have a value")

        if not self.tag:
            return self.value

        return f"<{self.tag}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"tag = {self.tag}\nvalue = {self.value}\nprops = {self.props}"



