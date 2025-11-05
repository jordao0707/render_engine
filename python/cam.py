import glm

class Cam:
    def __init__(self, position, target = None, up = None, fov = None, aspect = None, near = None, far = None):
        
        # Vetores de posição e orientação
        if(target is None): target = [0.0, 0.0, 0.0]
        if(up is None): up = [0.0, 1.0, 0.0]
        
        self.position = glm.vec3(position)
        self.target = glm.vec3(target)
        self.up = glm.vec3(up)

        # Parâmetros da projeção
        if(fov is None): fov = 45.0
        if(aspect is None): aspect = 800 / 600
        if(near is None): near = 0.1
        if(far is None): far = 100.0    
        
        self.fov = glm.radians(fov)
        self.aspect = aspect
        self.near = near
        self.far = far

    def get_view_matrix(self):
        return glm.lookAt(self.position, self.target, self.up)
    
    def get_projection_matrix(self):
        return glm.perspective(self.fov, self.aspect, self.near, self.far)