from textnode import TextNode, TextType
print("hello world")


def main():
    tnode = TextNode("hi", TextType.PLAIN, "https://google.com/image")
    print(tnode)


main()
