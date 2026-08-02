class HTMLNode:
    def __init__(self, tag:str|None = None , value:str|None = None, children:list["HTMLNode"]|None = None, props: dict[str, str]|None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        raise NotImplementedError("Method not implemented")
    
    def props_to_html(self)->str:
        if self.props is None:
            return ""
        string = ""
        for key, value in self.props.items():
            string += f' {key}="{value}"'
        return string
    
    def __repr__(self)->str:
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"
    

class LeafNode(HTMLNode):
    def __init__(self, tag:str, value:str|None, props: dict[str, str]|None = None):
        super().__init__(tag=tag, value= value, props=props)
        
    def to_html(self):
        if self.value is None:
            raise ValueError("All leaf nodes must have a value")
        if self.tag is None:
            return f"{self.value}"
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
       
    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"   
    

class ParentNode(HTMLNode):
    def __init__(self, tag:str, children:list["HTMLNode"],props:dict[str, str]|None= None):
        super().__init__(tag=tag, children=children, props=props)
    
    def to_html(self):
        if self.tag is None:
            raise ValueError("There is no tag")
        if self.children is None:
            raise ValueError("There are no childrens")
        children_html = ""
        
        for child in self.children:
            children_html += child.to_html()
            
        return (
            f"<{self.tag}{self.props_to_html()}>"
            f"{children_html}"
            f"</{self.tag}>"
        )
        
    def __repr__(self) -> str:
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"
