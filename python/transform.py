import numpy as np
import glm

class Transform:
    def __init__(self, position=[0, 0, 0], rotation=[0, 0, 0], scale=[1, 1, 1]):
        self.position = glm.vec3(*position)
        self.rotation = glm.vec3(*rotation)
        self.scale = glm.vec3(*scale)

    def get_model_matrix(self):
        """Gera a matriz modelo 4x4 (model matrix)"""
        model = glm.mat4(1.0)

        # Translate
        model = glm.translate(model, self.position)

        # Rotations (convertendo graus → radianos)
        model = glm.rotate(model, glm.radians(self.rotation.x), glm.vec3(1, 0, 0))
        model = glm.rotate(model, glm.radians(self.rotation.y), glm.vec3(0, 1, 0))
        model = glm.rotate(model, glm.radians(self.rotation.z), glm.vec3(0, 0, 1))

        # Scale
        model = glm.scale(model, self.scale)

        return model

    def move(self, delta):
        """Move o objeto pela cena."""
        self.position += glm.vec3(delta)

    def rotate(self, delta):
        """Rotaciona o objeto."""
        self.rotation += glm.vec3(delta)

    def set_position(self, x, y, z):
        self.position = glm.vec3(x, y, z)

    def set_rotation(self, x, y, z):
        self.rotation = glm.vec3(x, y, z)

    def set_scale(self, x, y, z):
        self.scale = glm.vec3(x, y, z)