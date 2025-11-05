import OpenGL.GL.shaders as gls
from OpenGL.GL import *
import glm

class Shader:
    def __init__(self, vertex_source, fragment_source):
        self.vertex_source = vertex_source
        self.fragment_source = fragment_source

        self.vsId = gls.compileShader(self.vertex_source, GL_VERTEX_SHADER)
        self.fsId = gls.compileShader(self.fragment_source, GL_FRAGMENT_SHADER)
        self.shaderId = gls.compileProgram(self.vsId, self.fsId)

    def shader_on(self):
        if self.shaderId is not None:
            glUseProgram(self.shaderId)
        else:
            raise RuntimeError("Shader program has not been compiled and linked.")
            
    def shader_off(self):
        glUseProgram(0)
    
    def setUniform(self, name, a, b=None, c=None, d=None):
        location = glGetUniformLocation(self.shaderId, name)
        if location == -1:
            raise ValueError(f"Uniform '{name}' not found in shader program.")
        
        if b is None:
            glUniform1f(location, a)
        elif c is None:
            glUniform2f(location, a, b)
        elif d is None:
            glUniform3f(location, a, b, c)
        else:
            glUniform4f(location, a, b, c, d) 

    def setUniformv(self, name, values):
        location = glGetUniformLocation(self.shaderId, name)
        if location == -1:
            raise ValueError(f"Uniform '{name}' not found in shader program.")
        
        length = len(values)
        if length == 1:
            glUniform1fv(location, 1, values)
        elif length == 2:
            glUniform2fv(location, 1, values)
        elif length == 3:
            glUniform3fv(location, 1, values)
        elif length == 4:
            glUniform4fv(location, 1, values)
        else:
            raise ValueError("setUniformv supports only vectors of length 1 to 4.")
    
    def setUniformMatrix(self, name, matrix):
        location = glGetUniformLocation(self.shaderId, name)
        if location == -1:
            raise ValueError(f"Uniform '{name}' not found in shader program.")
        # Assuming matrix is a glm.mat4
        glUniformMatrix4fv(location, 1, GL_FALSE, glm.value_ptr(matrix))