import glfw
from OpenGL.GL import *
import OpenGL.GL.shaders as gls
import numpy as np
import glm

from shader import *  # Importa a classe Shader do arquivo shader.py
from object import * # Importa a classe Object do arquivo object.py
from cam import *    # Importa a classe Cam do arquivo cam.py
from light import * # Importa a classe Light do arquivo light.py

fragment_shader_source = "shaders/phong/fragment_shader.glsl"
vertex_shader_source = "shaders/phong/vertex_shader.glsl"
object_filename = "obj/macaco.obj"

newObject = None
newLight = None
newShader = None
window = None
newCam = None

VAO = None

currentColor = [0.0, 0.0, 0.0]
currentAngle = 45.0
R = glm.mat4(1.0)

def init_window():
    global window

    if not glfw.init():
        raise Exception("Não foi possível inicializar o GLFW")

    # Cria janela e contexto
    window = glfw.create_window(800, 600, "Triângulo OpenGL + GLFW", None, None)
    if not window:
        glfw.terminate()
        raise Exception("Falha ao criar janela GLFW")

    glfw.make_context_current(window)
    glfw.set_key_callback(window, keyboard_callback)
    
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glEnable(GL_DEPTH_TEST)

def init_light():
    global newLight
    newLight = Light("newLight", [100.0, 100.0, 100.0], [0.4, 0.2, 0.2])

def init_cam():
    global newCam
    newCam = Cam(position=[5.0, 5.0, -5.0])

def init_object(filename):
    global newObject
    newObject = Object(filename, flat=False)

def init_vectors():
    global VAO 
    vertices = newObject.mesh.getVertexNp(justNormal = True)

    # Cria VAO e torna ativo
    VAO = glGenVertexArrays(1)
    glBindVertexArray(VAO)
    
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
    EBO = glGenBuffers(1)
    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, EBO)
    glBufferData(GL_ELEMENT_ARRAY_BUFFER, newObject.getFacesNp().nbytes, newObject.getFacesNp(), GL_STATIC_DRAW)

    # Desativa o VAO
    glBindBuffer(GL_ARRAY_BUFFER, 0)
    glBindVertexArray(0)


def init_shader():
    global newShader
    with open(vertex_shader_source, 'r') as file:
        VERTEX_SHADER_SRC = file.read()
    with open(fragment_shader_source, 'r') as file:
        FRAGMENT_SHADER_SRC = file.read()
    # Compila e usa o programa de shader
    newShader = Shader(VERTEX_SHADER_SRC, FRAGMENT_SHADER_SRC)  


def send_mvp_matrix(shader):  
    global R  
    # uniform model
    R = glm.rotate(glm.mat4(1.0), currentAngle, glm.vec3(1.0,1.0,1.0));
    shader.setUniformMatrix("model", R)    
    # uniform view
    view = newCam.get_view_matrix()
    shader.setUniformMatrix("view", view)    
    # uniform projection
    projection = newCam.get_projection_matrix()
    shader.setUniformMatrix("projection", projection)

def send_ilumination_vectors(shader):
    diffuseColor, specularColor, ambientColor, shininess = newObject.material.to_array()
    lightPos, lightColor = newLight.to_array()
    # light props
    shader.setUniformv("lightPos", lightPos)
    shader.setUniformv("lightColor", lightColor)
    # material props
    newShader.setUniformv("diffuseColor", diffuseColor) 
    newShader.setUniformv("specularColor", specularColor) 
    newShader.setUniformv("ambientColor", ambientColor)   

def render():
    global newShader
    
    # Limpa a tela
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # ativa o shader e o VAO
    newShader.shader_on()
    glBindVertexArray(VAO)
    
    # uniform mvp
    send_mvp_matrix(newShader)
    # iluminação
    send_ilumination_vectors(newShader)
    # uniform material
    # TODO: por como atributo do objeto
   

    # Draw
    faces = newObject.getFacesNp()
    elementsSize = len(faces) * faces.shape[1]
    glDrawElements(GL_TRIANGLES, elementsSize, GL_UNSIGNED_INT, None)
    
    # Desativa os buffers
    glBindVertexArray(0)
    newShader.shader_off()

def update():
    global currentAngle
    currentAngle += 0.05
    

def keyboard_callback(window, key, scancode, action, mods):
    global currentColor, currentAngle
    if key == glfw.KEY_ESCAPE and action == glfw.PRESS:
        glfw.set_window_should_close(window, True)

    if key == glfw.KEY_SPACE and action == glfw.PRESS:
        currentColor[0] = np.random.rand()
        currentColor[1] = np.random.rand()
        currentColor[2] = np.random.rand()
        # print(f"New color: {currentColor}")

    if key == glfw.KEY_S and action == glfw.PRESS:
        currentAngle += 0.1
    if key == glfw.KEY_W and action == glfw.PRESS:
       currentAngle -= 0.1
    


# ---------- Main ----------
def main():

    init_object(object_filename)

    init_window()
    init_cam()
    init_light()
    init_vectors()
    init_shader()

    # Loop principal
    while not glfw.window_should_close(window):
        glfw.poll_events()
        render()
        update()
        glfw.swap_buffers(window)
    
    # Limpeza
    glDeleteVertexArrays(1, VAO)
    glDeleteProgram(newShader.shaderId)
    glfw.terminate()




if __name__ == "__main__":
    main()
