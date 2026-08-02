from textnode import TextType , TextNode
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes:list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        parts = node.text.split(delimiter)
        
        if len(parts)%2 ==0:
            raise Exception("Invalid markdown syntax: missing closing delimiter")
        
        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(TextNode(part, text_type=text_type))
    
    return new_nodes


def extract_markdown_images(text)->list[str]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)",text)
     
def extract_markdown_links(text):
    return re.findall(
        r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)",
        text,
    )
    
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes:list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        
        if len(images) == 0:
            new_nodes.append(node)
            continue
        
        remaining = node.text
        
        for alt, url in images:
            before, remaining = remaining.split(f"![{alt}]({url})",1,)
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            
            new_nodes.append(TextNode(alt, TextType.IMAGE, url,))
            
        if remaining:
            new_nodes.append(TextNode(remaining, TextType.TEXT))
                
    return new_nodes
    
def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes:list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        
        if len(links) == 0:
            new_nodes.append(node)
            continue
        
        remaining = node.text
        
        for text, url in links:
            before, remaining = remaining.split(f"[{text}]({url})",1,)
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            
            new_nodes.append(TextNode(text, TextType.LINK, url,))
            
        if remaining:
            new_nodes.append(TextNode(remaining, TextType.TEXT))
                
    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]

    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)

    return nodes
    