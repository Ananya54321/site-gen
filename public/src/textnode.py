from enum import Enum


class TextType(Enum):
    PLAIN_TEXT
    BOLD_TEXT
    ITALIC_TEXT
    CODE_TEXT
    LINK_FORMAT
    IMAGE_FORMAT


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None):
        self.text = text
        self.text_type = text_type
        self.url = url






