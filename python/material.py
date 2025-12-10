class Material:
    def __init__(   self, 
                    name = None,
                    ambient = [0, 0, 0], 
                    diffuse = [0, 0, 1], 
                    specular = [1, 1, 1], 
                    emission = [0, 0, 0],
                    shininess = 64):
        self.name = name
        self.ambient = ambient
        self.diffuse = diffuse
        self.specular = specular
        self.emission = emission
        self.shininess = shininess