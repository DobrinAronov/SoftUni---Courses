from project.decoration.base_decoration import BaseDecoration


class DecorationRepository:
    def __init__(self):
        self.decorations: list[BaseDecoration] = []

    def add(self, decoration) -> None:
        self.decorations.append(decoration)

    def remove(self, decoration) -> bool:
        if decoration not in self.decorations:
            return False

        self.decorations.remove(decoration)
        return True

    def find_by_type(self, decoration_type: str) -> BaseDecoration | str:
        found_decoration = next((d for d in self.decorations if d.__class__.__name__ == decoration_type), None)
        if found_decoration is None:
            return  "None"
        return found_decoration
