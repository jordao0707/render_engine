import glm

class Cam:
    def __init__(   self, 
                    position = [5, 5, 5], target = [0, 0, 0], up = [0, 1, 0], 
                    fov = 45.0, aspect = 800/600, near = 0.1, far = 100.0):
        
        # Vetores de posição e orientação
        self.position = glm.vec3(position)
        self.target = glm.vec3(target)
        self.up = glm.vec3(up)

        # Parâmetros da projeção        
        self.fov = glm.radians(fov)
        self.aspect = aspect
        self.near = near
        self.far = far

    def get_view_matrix(self):
        return glm.lookAt(self.position, self.target, self.up)
    
    def get_projection_matrix(self):
        return glm.perspective(self.fov, self.aspect, self.near, self.far)