class Light:
    def __init__(self, name, 
                    position = [5, 5, 5],  
                    ambient=[0.03, 0.03, 0.03],
                    diffuse=[1.0, 1.0, 1.0],
                    specular=[1.0, 1.0, 1.0]):
        self.name = name
        self.position = position
        self.ambient = ambient
        self.diffuse = diffuse
        self.specular = specular
    
    def __repr__(self):
        return f"nome:{self.name} position: {self.position}, ambient:{self.ambient}, diffuse:{self.diffuse}, specular:{self.specular} \n"
    
    def to_array(self):
        return [self.position, self.ambient, self.diffuse, self.specular]