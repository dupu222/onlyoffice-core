import zipfile
import xml.dom.minidom
import os
import sys

def list_ooxml_structure(file_path):
    print(f"Analyzing {file_path}...")
    try:
        with zipfile.ZipFile(file_path, 'r') as z:
            for name in z.namelist():
                if name.endswith('.xml'):
                    # Simple heuristic to find content xmls
                    if 'document' in name or 'content' in name or 'styles' in name:
                        print(f"\nStructure of {name}:")
                        with z.open(name) as f:
                            data = f.read()
                            try:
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
                                print(f"  Error parsing XML: {e}")

    except Exception as e:
        print(f"Error analyzing {file_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_docx.py <path_to_file>")
        sys.exit(1)

    file_path = sys.argv[1]
    list_ooxml_structure(file_path)
