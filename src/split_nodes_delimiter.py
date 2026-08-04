from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    newlist = []
    for node in old_nodes:
        if node.texttype !=TextType.PLAIN:
            newlist.append(node)
            continue
        newnodes = node.text.split(delimiter)
        if len(newnodes) % 2 != 1:
            raise ValueError("Invalid markdown syntax")
        else:
            for i in range(len(newnodes)):
                if newnodes[i]=="":
                    continue
                if i%2==0:
                    newlist.append(TextNode(newnodes[i], TextType.PLAIN))
                else:
                    newlist.append(TextNode(newnodes[i], text_type))
    return newlist

    








