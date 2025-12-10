import glfw
from OpenGL.GL import *

from shader import *  # Importa a classe Shader do arquivo shader.py
from object import * # Importa a classe Object do arquivo object.py
from cam import *    # Importa a classe Cam do arquivo cam.py
from light import * # Importa a classe Light do arquivo light.py
from mesh import * # Importa a classe Mesh do arquivo mesh.py
from object_loader import *

fragment_shader_source = "shaders/phong/fragment_shader.glsl"
vertex_shader_source = "shaders/phong/vertex_shader.glsl"
obj_path = "obj/cube.obj"
mtl_path = "mtl/monkey.mtl"

window = None
new_object = None
new_light = None
new_shader = None
new_cam = None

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
    
    glClearColor(1, 1, 1, 1.0)
    glEnable(GL_DEPTH_TEST)


def init_shader():
    global new_shader
    with open(vertex_shader_source, 'r') as file:
        VERTEX_SHADER_SRC = file.read()
    with open(fragment_shader_source, 'r') as file:
        FRAGMENT_SHADER_SRC = file.read()
    new_shader = Shader(VERTEX_SHADER_SRC, FRAGMENT_SHADER_SRC)  
 
def init_entities():
    global new_object, new_light, new_cam
    new_object = Object("new_object")
    new_object.mesh = read_obj(obj_path, smooth = False)[0]
    new_object.material = read_mtl(mtl_path)[0]
    
    new_light = Light("new_light", position=[5.0, 5.0, 5.0])
     
    new_cam = Cam(position=[5.0, 5.0, -5.0])

def render():
    # Limpa a tela
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    new_object.draw(new_shader, new_cam, [new_light])

def update():
    new_object.transform.rotate(0.5)
    

def keyboard_callback(window, key, scancode, action, mods):
    if key == glfw.KEY_ESCAPE and action == glfw.PRESS:
        glfw.set_window_should_close(window, True)

# ---------- Main ----------
def main():
    global new_light, new_cam, new_object

    init_window()
    init_shader()
    init_entities()

    # Loop principal
    while not glfw.window_should_close(window):
        glfw.poll_events()
        render()
        update()
        glfw.swap_buffers(window)
    
    # Limpeza
    glDeleteProgram(new_shader.shaderId)


if __name__ == "__main__":
    main()