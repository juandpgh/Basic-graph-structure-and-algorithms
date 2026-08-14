class Graph:
    def __init__(self, node_list, directed = False):
        self.edge_dict: dict[str,set[Edge]] = {key: set() for key in node_list}
        self._directed: bool = directed

        self._negative_weight: bool = False
        self._weighed: bool = False

    def __str__(self):
        str_rep = ""
        for source,edge_set in self.edge_dict.items():
            str_rep += f"{source}: "
            for edge in edge_set:
                str_rep += str(edge) +","
            str_rep = str_rep.rstrip(",") + "\n"
        return str_rep
    
    def __validate_information(self,source: str, dest: str, weight: int) -> bool:
        return (not isinstance(source,str) or 
            not isinstance(dest,str) or
            not isinstance(weight,int) or
            source not in self.edge_dict or 
            dest not in self.edge_dict
            or source == dest)
    
    def add_node(self, node: str) -> None: # O(1)
        if node in self.edge_dict or not isinstance(node,str):
            print(f"Node '{node}' couldn't be added.")
            return

        self.edge_dict[node] = set()

    def delete_node(self,node: str) -> None: # O(1)
        if node not in self.edge_dict:
            return
    
        del self.edge_dict[node]
    
    def add_edge(self, source: str, dest: str, weight: int = 1) -> None: # O(1)
        if self.__validate_information(source,dest,weight):
            print(f"Edge '{source} --{weight}--> {dest}' couldn't be added.")
            return

        self.edge_dict[source].add(Edge(source,dest,weight))
        if not self._directed:
            self.edge_dict[dest].add(Edge(dest,source,weight))

    def delete_edge(self, source: str, dest: str) -> None: # O(1)
        self.edge_dict[source].discard(Edge(source,dest))
