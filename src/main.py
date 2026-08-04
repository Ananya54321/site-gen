from copystatic import copy_static
from generate_page import generate_pages_recursive
import sys

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = '/'



    copy_static()

    generate_pages_recursive(
        "content",
        "template.html",
        "docs",
        basepath
    )


main()
