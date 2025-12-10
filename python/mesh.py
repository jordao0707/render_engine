import numpy as np
import glm

from OpenGL.GL import *

from vertex import *
from material import *

class Mesh:
    def __init__(self, vertices = None, faces = None):
        self.vertices = vertices or []
        self.faces = faces or []
 
        if self.vertices and self.faces:
            self.elements_size = len(faces) * len(faces[0])
            self.vao = self.create_vao()

    def get_vertex(self, justNormal=False, justTexture=False, justColor=False, withColor=False):
        vertices = map(lambda v: v.to_array(justNormal,justTexture,justColor,withColor), self.vertices)
        return np.array(list(vertices), dtype=np.float32)
    
    def get_faces(self):
        return np.array(self.faces, dtype=np.uint32)

    def create_vao(self):
        vertices = self.get_vertex(justNormal = True)
        faces = self.get_faces()

        # Cria VAO e torna ativo
        vao = glGenVertexArrays(1)
        glBindVertexArray(vao)
        
        # Cria VBO vertices 
        vbo_vertex = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, vbo_vertex)
        glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

        # Atributo posição
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 6 * 4, ctypes.c_void_p(0))
        glEnableVertexAttribArray(0)

        # Cria VBO normais 
        vbo_normal = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, vbo_normal)
        glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)   
        
        # Atributo normal
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 6 * 4, ctypes.c_void_p(3*4))
        glEnableVertexAttribArray(1)

        # Cria EBO
        ebo = glGenBuffers(1)
        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, ebo)
        glBufferData(GL_ELEMENT_ARRAY_BUFFER, faces.nbytes, faces, GL_STATIC_DRAW)

        # Desativa o VAO
        glBindBuffer(GL_ARRAY_BUFFER, 0)
        glBindVertexArray(0)

        return vao

    def bind(self):
        glBindVertexArray(self.vao)

    def unbind(self):
        glBindVertexArray(0)
    
    def draw(self):
        glDrawElements(GL_TRIANGLES, self.elements_size, GL_UNSIGNED_INT, None)