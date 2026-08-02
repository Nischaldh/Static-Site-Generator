import os

from block_mardown import markdown_to_html_node


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        markdown = f.read()

    with open(template_path, "r") as f:
        template = f.read()

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    page = template.replace("{{ Title }}", title)
    page = page.replace("{{ Content }}", html)

    # Replace root-relative links/images
    page = page.replace('href="/', f'href="{basepath}')
    page = page.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(page)

def extract_title(md: str) -> str:
    lines = md.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise ValueError("no title found")

def generate_pages_recursive(content_dir, template_path, dest_dir, basepath):
    os.makedirs(dest_dir, exist_ok=True)

    for item in os.listdir(content_dir):
        src_path = os.path.join(content_dir, item)
        dst_path = os.path.join(dest_dir, item)

        if os.path.isfile(src_path):
            if item.endswith(".md"):
                generate_page(
                    src_path,
                    template_path,
                    dst_path.replace(".md", ".html"),
                    basepath,
                )
        else:
            generate_pages_recursive(
                src_path,
                template_path,
                dst_path,
                basepath,
            )