import numpy as np

class Material:
    def __init__(   self, filePath = None, 
                    name = None,
                    ambient = [0, 0, 0], 
                    diffuse = [0, 0, 1], 
                    specular = [1, 1, 1], 
                    emission = [0, 0, 0],
                    shininess = 64, 
                    opacity = 1, 
                    refraction = 1.0,
                    illuminationModel = 0, 
                    path_tex_diffuse = None, 
                    path_tex_specular = None, 
                    path_normal_map = None):
        if(not filePath):
            self.name = name
            self.ambient = ambient
            self.diffuse = diffuse
            self.specular = specular
            self.emission = emission
            self.shininess = shininess
            self.opacity = opacity
            self.refraction = refraction 
            self.illuminationModel = illuminationModel
        else:
            self.read(filePath)

    def read(self, filePath):  
        with open(filePath, "r") as file:
           for line in file:
            if(line.startswith("newmtl ")):
                self.name = line.split()[1]
            if(line.startswith("Ns ")):            
                self.shininess = line.split()[1]
            if(line.startswith("Ka ")):
                self.ambient = line.split()[1:]
            if(line.startswith("Kd ")):            
                self.diffuse = line.split()[1:]
            if(line.startswith("Ks ")):            
                self.specular = line.split()[1:]
            if(line.startswith("Ni ")):            
                self.refraction = line.split()[1]    
            if(line.startswith("d ")):            
                self.opacity = line.split()[1]
            if(line.startswith("illum ")):                
                self.illuminationModel = line.split()[1]
            
    def to_array(self):
        return [np.array(self.ambient, dtype=np.float32), 
                np.array(self.diffuse, dtype=np.float32), 
                np.array(self.specular, dtype=np.float32), 
                self.shininess]

        