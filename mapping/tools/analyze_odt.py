import zipfile
import xml.dom.minidom
import os
import sys

def analyze_odt(odt_path):
    print(f"Analyzing ODT: {odt_path}...")
    try:
        if not os.path.exists(odt_path):
            print(f"File not found: {odt_path}")
            return

        with zipfile.ZipFile(odt_path, 'r') as z:
            # List interesting XML files
            targets = ['content.xml', 'styles.xml', 'meta.xml', 'settings.xml']

            for target in targets:
                if target in z.namelist():
                    print(f"\n--- Structure of {target} ---")
                    with z.open(target) as f:
                        data = f.read()
                        try:
                            dom = xml.dom.minidom.parseString(data)
                            unique_tags = set()

                            def walk(node, depth=0):
                                if node.nodeType == node.ELEMENT_NODE:
                                    tag_name = node.tagName

                                    # Collect attributes for this tag
                                    attrs = []
                                    if node.attributes:
                                        for i in range(node.attributes.length):
                                            attr = node.attributes.item(i)
                                            attrs.append(f"{attr.name}")

                                    # Create a signature for unique check (tag + attribute names)
                                    # simplifying to just tag name for brevity in large trees,
                                    # or maybe tag + specific key attributes like 'style:family'

                                    sig = tag_name
                                    if tag_name not in unique_tags:
                                        attr_str = ", ".join(attrs) if attrs else ""
                                        print(f"{'  ' * depth}{tag_name} [{attr_str}]")
                                        unique_tags.add(tag_name)

                                    for child in node.childNodes:
                                        walk(child, depth + 1)

                            walk(dom.documentElement)
                        except Exception as e:
                            print(f"  Error parsing XML: {e}")
                else:
                    print(f"\n[!] {target} not found in archive.")

    except Exception as e:
        print(f"Error analyzing {odt_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_odt.py <path_to_odt>")
        sys.exit(1)

    odt_file = sys.argv[1]
    analyze_odt(odt_file)
