import zipfile
import xml.dom.minidom
import os
import sys

def list_ooxml_structure(docx_path):
    print(f"Analyzing {docx_path}...")
    try:
        with zipfile.ZipFile(docx_path, 'r') as z:
            # List all files in the zip
            # print("Files in archive:")
            # for name in z.namelist():
            #     print(f"  {name}")

            # Analyze word/document.xml which contains the main content
            if 'word/document.xml' in z.namelist():
                print("\nStructure of word/document.xml:")
                with z.open('word/document.xml') as f:
                    data = f.read()
                    dom = xml.dom.minidom.parseString(data)

                    # Recursively print unique tags
                    unique_tags = set()
                    def walk(node, depth=0):
                        if node.nodeType == node.ELEMENT_NODE:
                            tag_name = node.tagName
                            if tag_name not in unique_tags:
                                print(f"{'  ' * depth}{tag_name}")
                                unique_tags.add(tag_name)
                            for child in node.childNodes:
                                walk(child, depth + 1)

                    walk(dom.documentElement)

            # Analyze styles
            if 'word/styles.xml' in z.namelist():
                 print("\nStructure of word/styles.xml:")
                 with z.open('word/styles.xml') as f:
                    data = f.read()
                    dom = xml.dom.minidom.parseString(data)
                    unique_tags = set()
                    def walk(node, depth=0):
                        if node.nodeType == node.ELEMENT_NODE:
                            tag_name = node.tagName
                            if tag_name not in unique_tags:
                                print(f"{'  ' * depth}{tag_name}")
                                unique_tags.add(tag_name)
                            for child in node.childNodes:
                                walk(child, depth + 1)
                    walk(dom.documentElement)

    except Exception as e:
        print(f"Error analyzing {docx_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_docx.py <path_to_docx>")
        sys.exit(1)

    docx_file = sys.argv[1]
    list_ooxml_structure(docx_file)
