from enum import Enum
import re


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    QUOTE = "quote"
    CODE = "code"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

    
def block_to_block_type(block):
    ordered = True
    if re.match(r"^#{1,6} .+$", block):
        return BlockType.HEADING

    if re.match(r"^```[\s\S]*```$", block):
        return BlockType.CODE

    lines = block.split("\n")

    if all(re.match(r"^> ?", line) for line in lines):
        return BlockType.QUOTE

    if all(re.match(r"^- .+", line) for line in lines):
        return BlockType.UNORDERED_LIST

    for i, line in enumerate(lines, start=1):
        if not re.match(rf"^{i}\. .+", line):
            ordered = False
            break

    if ordered:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
