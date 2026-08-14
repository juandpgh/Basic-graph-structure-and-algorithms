class Edge:
    def __init__(self, _from: str, _to: str, weight: int = 1):
        self._from = _from
        self._to = _to
        self._weight = weight

    def __str__(self):
        return "(" + self._to + "," + str(self._weight) + ")"

    def __hash__(self):
        return hash((self._from,self._to))

    def __iter__(self):
        return iter((self._to,self._weight))

    def __getitem__(self, key) -> tuple[str,int]:
        if self._from == key:
            return (self._to,self._weight)

    def __eq__(self, value) -> bool:
        if not isinstance(value,Edge):
            return NotImplemented
        if (self._from == value._from) and (self._to == value._to):
            return True
        return False
