import OpenGL.GL.shaders as gls
from OpenGL.GL import *
import glm
import numpy as np

class Shader:
    def __init__(self, vertex_source, fragment_source):
        self.vertex_source = vertex_source
        self.fragment_source = fragment_source

        self.vsId = gls.compileShader(self.vertex_source, GL_VERTEX_SHADER)
        self.fsId = gls.compileShader(self.fragment_source, GL_FRAGMENT_SHADER)
        self.shaderId = gls.compileProgram(self.vsId, self.fsId)

    def on(self):
        if self.shaderId is not None:
            glUseProgram(self.shaderId)
        else:
            raise RuntimeError("Shader program has not been compiled and linked.")
            
    def off(self):
        glUseProgram(0)
    
    def setUniformf(self, name, a, b=None, c=None, d=None):
        location = glGetUniformLocation(self.shaderId, name)
        if location == -1:
            raise ValueError(f"Uniform '{name}' not found in shader program.")
        
        if b is None:
            glUniform1f(location, float(a))
        elif c is None:
            glUniform2f(location, float(a), float(b))
        elif d is None:
            glUniform3f(location, float(a), float(b), float(c))
        else:
            glUniform4f(location, float(a), float(b), float(c), float(d)) 

    def setUniformfv(self, name, values):
        location = glGetUniformLocation(self.shaderId, name)
        if location == -1:
            raise ValueError(f"Uniform '{name}' not found in shader program.")
        
        array_value = np.array(values, dtype=np.float32)
        length = len(values)
        if length == 1:
            glUniform1fv(location, 1, array_value)
        elif length == 2:
            glUniform2fv(location, 1, array_value)
        elif length == 3:
            glUniform3fv(location, 1, array_value)
        elif length == 4:
            glUniform4fv(location, 1, array_value)
        else:
            raise ValueError("setUniformv supports only vectors of length 1 to 4.")
    
    def setUniformMatrix(self, name, matrix):
        location = glGetUniformLocation(self.shaderId, name)
        if location == -1:
            raise ValueError(f"Uniform '{name}' not found in shader program.")
        # Assuming matrix is a glm.mat4
        glUniformMatrix4fv(location, 1, GL_FALSE, glm.value_ptr(matrix))