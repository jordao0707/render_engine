class Light:
    def __init__(self, name, position, color=[1,1,1]):
        self.name = name
        self.position = position
        self.color = color
    
    def __repr__(self):
        return f"nome:{name} position: {position}, color: {color} \n"
    
    def to_array(self):
        return [self.position, self.color]