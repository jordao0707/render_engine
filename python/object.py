from material import *
from mesh import *
from transform import *

class Object:
    def __init__(self, name = None, mesh = None, material = None, transform = None):
        self.name = name 
        self.mesh = mesh if mesh is not None else Mesh()
        self.material = material if material is not None else Material()
        self.transform = transform if transform is not None else Transform()
    
    def draw(self, shader, cam, lights):
        shader.on()
       
        model = self.transform.get_model_matrix()
        view = cam.get_view_matrix()
        projection = cam.get_projection_matrix()
        
        # MVP
        shader.setUniformMatrix("model", model)   
        shader.setUniformMatrix("view", view)    
        shader.setUniformMatrix("projection", projection)
        
        # MATERIAL
        shader.setUniformfv("material.ambient", self.material.ambient) 
        shader.setUniformfv("material.diffuse", self.material.diffuse) 
        shader.setUniformfv("material.specular", self.material.specular)        
        shader.setUniformf("material.shininess", self.material.shininess) 
         
        
        # ILUMINATION
        light = lights[0]
        shader.setUniformfv("light.position", light.position)
        shader.setUniformfv("light.ambient", light.ambient)
        shader.setUniformfv("light.diffuse", light.diffuse)
        shader.setUniformfv("light.specular", light.specular)
  
        shader.setUniformfv("view_position", cam.position)

        
        self.mesh.bind()
        self.mesh.draw()
        self.mesh.unbind()
        
        shader.off()