# phong_sphere.py
import glfw
from OpenGL.GL import *
import numpy as np
import ctypes
import math
import sys
from time import time

# ---------- Shaders ----------
VERTEX_SHADER_SRC = """
#version 330 core
layout(location = 0) in vec3 aPos;
layout(location = 1) in vec3 aNormal;

uniform mat4 model;
uniform mat4 view;
uniform mat4 projection;
uniform mat3 normalMatrix;

out vec3 FragPos;
out vec3 Normal;

void main()
{
    FragPos = vec3(model * vec4(aPos, 1.0));
    Normal = normalize(normalMatrix * aNormal);
    gl_Position = projection * view * vec4(FragPos, 1.0);
}
"""

FRAGMENT_SHADER_SRC = """
#version 330 core
struct Light {
    vec3 position;
    vec3 ambient;
    vec3 diffuse;
    vec3 specular;
};

struct Material {
    vec3 ambient;
    vec3 diffuse;
    vec3 specular;
    float shininess;
};

in vec3 FragPos;
in vec3 Normal;

out vec4 FragColor;

uniform vec3 viewPos;
uniform Light light;
uniform Material material;

void main()
{
    // Ambient
    vec3 ambient = light.ambient * material.ambient;

    // Diffuse
    vec3 norm = normalize(Normal);
    vec3 lightDir = normalize(light.position - FragPos);
    float diff = max(dot(norm, lightDir), 0.0);
    vec3 diffuse = light.diffuse * (diff * material.diffuse);

    // Specular (Blinn-Phong)
    vec3 viewDir = normalize(viewPos - FragPos);
    vec3 halfway = normalize(lightDir + viewDir);
    float spec = pow(max(dot(norm, halfway), 0.0), material.shininess);
    vec3 specular = light.specular * (spec * material.specular);

    vec3 result = ambient + diffuse + specular;
    FragColor = vec4(result, 1.0);
}
"""

# ---------- Utilities: shader compile/link ----------
def compile_shader(source, shader_type):
    shader = glCreateShader(shader_type)
    glShaderSource(shader, source)
    glCompileShader(shader)
    success = glGetShaderiv(shader, GL_COMPILE_STATUS)
    if not success:
        log = glGetShaderInfoLog(shader).decode()
        raise RuntimeError(f"Shader compile error: {log}")
    return shader

def create_program(vs_src, fs_src):
    vs = compile_shader(vs_src, GL_VERTEX_SHADER)
    fs = compile_shader(fs_src, GL_FRAGMENT_SHADER)
    prog = glCreateProgram()
    glAttachShader(prog, vs)
    glAttachShader(prog, fs)
    glLinkProgram(prog)
    success = glGetProgramiv(prog, GL_LINK_STATUS)
    if not success:
        log = glGetProgramInfoLog(prog).decode()
        raise RuntimeError(f"Program link error: {log}")
    glDeleteShader(vs)
    glDeleteShader(fs)
    return prog

# ---------- Mesh: UV sphere ----------
def create_uv_sphere(radius=1.0, sector_count=64, stack_count=64):
    vertices = []
    normals = []
    indices = []

    for i in range(stack_count + 1):
        stack_angle = math.pi / 2 - i * math.pi / stack_count  # from pi/2 to -pi/2
        xy = radius * math.cos(stack_angle)
        z = radius * math.sin(stack_angle)

        for j in range(sector_count + 1):
            sector_angle = j * 2 * math.pi / sector_count  # 0 to 2pi
            x = xy * math.cos(sector_angle)
            y = xy * math.sin(sector_angle)
            vertices.extend([x, y, z])
            # normal for sphere is the normalized position
            nx, ny, nz = x / radius, y / radius, z / radius
            normals.extend([nx, ny, nz])

    # indices
    for i in range(stack_count):
        k1 = i * (sector_count + 1)      # beginning of current stack
        k2 = k1 + sector_count + 1       # beginning of next stack

        for j in range(sector_count):
            if i != 0:
                indices.extend([k1 + j, k2 + j, k1 + j + 1])
            if i != (stack_count - 1):
                indices.extend([k1 + j + 1, k2 + j, k2 + j + 1])

    vertices = np.array(vertices, dtype=np.float32)
    normals = np.array(normals, dtype=np.float32)
    indices = np.array(indices, dtype=np.uint32)
    return vertices, normals, indices

# ---------- Matrix helpers ----------
def perspective(fovy, aspect, near, far):
    f = 1.0 / math.tan(fovy / 2)
    M = np.zeros((4,4), dtype=np.float32)
    M[0,0] = f / aspect
    M[1,1] = f
    M[2,2] = (far + near) / (near - far)
    M[2,3] = (2 * far * near) / (near - far)
    M[3,2] = -1.0
    return M

def look_at(eye, center, up):
    f = np.array(center) - np.array(eye)
    f = f / np.linalg.norm(f)
    upn = np.array(up) / np.linalg.norm(up)
    s = np.cross(f, upn)
    s = s / np.linalg.norm(s)
    u = np.cross(s, f)
    M = np.identity(4, dtype=np.float32)
    M[0,0:3] = s
    M[1,0:3] = u
    M[2,0:3] = -f
    T = np.identity(4, dtype=np.float32)
    T[0:3,3] = -np.array(eye)
    return M @ T

def rotation_y(theta):
    c = math.cos(theta)
    s = math.sin(theta)
    M = np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1]], dtype=np.float32)
    return M

# ---------- Main ----------
def main():
    if not glfw.init():
        print("Failed to init GLFW", file=sys.stderr)
        return

    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
    # glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT, GL_TRUE)  # for mac

    width, height = 800, 600
    window = glfw.create_window(width, height, "Phong Lighting (Modern OpenGL, Python)", None, None)
    if not window:
        glfw.terminate()
        print("Failed to create GLFW window", file=sys.stderr)
        return

    glfw.make_context_current(window)
    glEnable(GL_DEPTH_TEST)

    # compile shaders
    program = create_program(VERTEX_SHADER_SRC, FRAGMENT_SHADER_SRC)

    # create sphere
    verts, norms, inds = create_uv_sphere(radius=1.0, sector_count=64, stack_count=64)
    n_vertices = verts.size // 3
    n_indices = inds.size
    print(verts)
    
    # VAO VBO EBO
    VAO = glGenVertexArrays(1)
    VBOs = glGenBuffers(2)  # 0 -> pos, 1 -> normals
    EBO = glGenBuffers(1)

    glBindVertexArray(VAO)

    # positions
    glBindBuffer(GL_ARRAY_BUFFER, VBOs[0])
    glBufferData(GL_ARRAY_BUFFER, verts.nbytes, verts, GL_STATIC_DRAW)
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 0, None)

    # normals
    glBindBuffer(GL_ARRAY_BUFFER, VBOs[1])
    glBufferData(GL_ARRAY_BUFFER, norms.nbytes, norms, GL_STATIC_DRAW)
    glEnableVertexAttribArray(1)
    glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 0, None)

    # indices
    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, EBO)
    glBufferData(GL_ELEMENT_ARRAY_BUFFER, inds.nbytes, inds, GL_STATIC_DRAW)

    glBindVertexArray(0)

    # Uniform locations
    glUseProgram(program)
    loc_model = glGetUniformLocation(program, "model")
    loc_view = glGetUniformLocation(program, "view")
    loc_proj = glGetUniformLocation(program, "projection")
    loc_normalMatrix = glGetUniformLocation(program, "normalMatrix")
    loc_viewPos = glGetUniformLocation(program, "viewPos")

    # Light uniforms
    loc_light_pos = glGetUniformLocation(program, "light.position")
    loc_light_ambient = glGetUniformLocation(program, "light.ambient")
    loc_light_diffuse = glGetUniformLocation(program, "light.diffuse")
    loc_light_specular = glGetUniformLocation(program, "light.specular")

    # Material uniforms
    loc_mat_ambient = glGetUniformLocation(program, "material.ambient")
    loc_mat_diffuse = glGetUniformLocation(program, "material.diffuse")
    loc_mat_specular = glGetUniformLocation(program, "material.specular")
    loc_mat_shininess = glGetUniformLocation(program, "material.shininess")

    # initial camera / light state
    cam_radius = 4.0
    cam_theta = math.radians(20.0)
    cam_phi = math.radians(20.0)
    light_pos = np.array([2.0, 2.0, 2.0], dtype=np.float32)
    rotating_light = True

    # set material and light (you can tune these)
    glUniform3f(loc_mat_ambient, 0.2, 0.1, 0.1)
    glUniform3f(loc_mat_diffuse, 0.8, 0.5, 0.3)
    glUniform3f(loc_mat_specular, 1.0, 1.0, 1.0)
    glUniform1f(loc_mat_shininess, 64.0)  # higher = smaller sharper specular

    glUniform3f(loc_light_ambient, 0.2, 0.2, 0.2)
    glUniform3f(loc_light_diffuse, 0.9, 0.9, 0.9)
    glUniform3f(loc_light_specular, 1.0, 1.0, 1.0)

    last_time = time()

    # input handling: keys
    def key_callback(window, key, scancode, action, mods):
        nonlocal cam_theta, cam_phi, rotating_light
        if action == glfw.PRESS or action == glfw.REPEAT:
            if key == glfw.KEY_ESCAPE:
                glfw.set_window_should_close(window, True)
            elif key == glfw.KEY_LEFT:
                cam_theta -= 0.1
            elif key == glfw.KEY_RIGHT:
                cam_theta += 0.1
            elif key == glfw.KEY_UP:
                cam_phi = min(cam_phi + 0.1, math.pi/2 - 0.01)
            elif key == glfw.KEY_DOWN:
                cam_phi = max(cam_phi - 0.1, -math.pi/2 + 0.01)
            elif key == glfw.KEY_L:
                rotating_light = not rotating_light

    glfw.set_key_callback(window, key_callback)

    # projection matrix
    proj = perspective(math.radians(45.0), width/height, 0.1, 100.0)
    glUniformMatrix4fv(loc_proj, 1, GL_FALSE, proj)

    # main loop
    while not glfw.window_should_close(window):
        now = time()
        dt = now - last_time
        last_time = now

        glfw.poll_events()

        # animate light
        if rotating_light:
            t = now
            light_pos = np.array([2.0*math.cos(t), 1.5*math.sin(t*0.7), 2.0*math.sin(t)], dtype=np.float32)

        # compute camera position from spherical coords
        cam_x = cam_radius * math.cos(cam_phi) * math.sin(cam_theta)
        cam_y = cam_radius * math.sin(cam_phi)
        cam_z = cam_radius * math.cos(cam_phi) * math.cos(cam_theta)
        eye = np.array([cam_x, cam_y, cam_z], dtype=np.float32)
        center = np.array([0.0, 0.0, 0.0], dtype=np.float32)
        up = np.array([0.0, 1.0, 0.0], dtype=np.float32)
        view = look_at(eye, center, up)

        # model matrix (rotate slowly)
        model = rotation_y(now * 0.4)

        # normal matrix is inverse transpose of upper-left 3x3 of model
        normalMatrix = np.linalg.inv(model[0:3,0:3]).T.astype(np.float32)

        # clear
        glViewport(0, 0, width, height)
        glClearColor(0.12, 0.12, 0.12, 1.0)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glUseProgram(program)

        # pass uniforms
        glUniformMatrix4fv(loc_model, 1, GL_FALSE, model)
        glUniformMatrix4fv(loc_view, 1, GL_FALSE, view)
        glUniformMatrix3fv(loc_normalMatrix, 1, GL_FALSE, normalMatrix)
        glUniform3f(loc_viewPos, float(eye[0]), float(eye[1]), float(eye[2]))
        glUniform3f(loc_light_pos, float(light_pos[0]), float(light_pos[1]), float(light_pos[2]))

        # draw
        glBindVertexArray(VAO)
        glDrawElements(GL_TRIANGLES, n_indices, GL_UNSIGNED_INT, None)
        glBindVertexArray(0)

        glfw.swap_buffers(window)

    # cleanup
    glDeleteVertexArrays(1, [VAO])
    glDeleteBuffers(2, VBOs)
    glDeleteBuffers(1, [EBO])
    glDeleteProgram(program)
    glfw.terminate()

if __name__ == "__main__":
    main()
