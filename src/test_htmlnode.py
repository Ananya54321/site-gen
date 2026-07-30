import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_props(self):
        hnode = HTMLNode(tag="p", value="hello world", props={
                "href": "https://www.google.com",
                "target": "_blank",
            })

        propstr = hnode.props_to_html()
        self.assertEqual(propstr, "href=https://www.google.com target=_blank")
