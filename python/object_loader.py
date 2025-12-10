import numpy as np

from vertex import *
from material import *
from mesh import *
from object import *


# Ler material .mtl
@staticmethod
def read_mtl(filePath):
    material = Material()
    with open(filePath, "r") as file:
        for line in file:
            if(line.startswith("newmtl ")):
                material.name = line.split()[1]
            if(line.startswith("Ns ")):            
                material.shininess = line.split()[1]
            if(line.startswith("Ka ")):
                material.ambient = line.split()[1:]
            if(line.startswith("Kd ")):            
                material.diffuse = line.split()[1:]
            if(line.startswith("Ks ")):            
                material.specular = line.split()[1:]
    return [material]

#  Ler arquivo .obj
@staticmethod
def read_obj(filePath, smooth = False):
    vertices, normals, faces = [], [], []

    with open(filePath, 'r') as file:
        for line in file:
            lineNumbers = line.strip().split("#")[0] # Remove comments
            # le vertex
            if lineNumbers.startswith('v '):
                _, x, y, z = lineNumbers.split() # obtem coord x, y, z e ignora o 'v'
                vertices.append(Vertex([float(x), float(y), float(z)]))
            # le normais
            elif lineNumbers.startswith('vn '):
                _, x, y, z = lineNumbers.split() # obtem coord x, y, z e ignora o 'vn'
                normals.append([float(x), float(y), float(z)])
            
            # processar faces, vertices e normais
            elif(lineNumbers.startswith('f ')):
                faceVertices = lineNumbers[1:].split() # obtem lista de atributo da face; ignora o 'f'
                # transformar poligonos em triangulos e itera sobre cada triângulo
                for triangleVertex in __triangulateFace(faceVertices):
                    face = []
                    for i, atrib in enumerate(triangleVertex):
                        v, n = __v(atrib), __n(atrib)
                        normal = normals[n] if n >= 0 else [0,0,0]
                        if(smooth):
                            __normalForVertex(v, vertices, normal, face)
                        else:
                            __normalForFace(v, vertices, normal, face)
                            
                    faces.append(face)
    return [Mesh(vertices, faces)]

# Atribui normais ao vertices na logica do Flat Shading
@staticmethod
def __normalForFace(vi, vertices, normal, face):
    # caso o vertice não tenho normal, ele atribui a normal no vertice e salva o indice na face
    vertex = vertices[vi]
    if(not vertex.hasNormal()):
        vertices[vi].normal = normal
        face.append(vi)
    # caso ele ja tenha normal, ele criar um novo vertice com a mesma posição e normal
    else:
        vertices.append(Vertex(vertex.position, normal))
        newVertex = len(vertices) - 1
        face.append(newVertex)

# Atribui normais ao vertices na logica do phong Shading
@staticmethod
def __normalForVertex(vi, vertices, normal, face):
    vertex = vertices[vi]
    # se o vetor não tem normal apenas atribui uma nova
    if(not vertex.hasNormal()):
        vertices[vi].normal = normal
    # caso não, atribui a resultante(n1 + n2) normalizada. 
    # no fim as normais atribuidas ao vertice resultaram num vetor correto 
    else:
        n1 = vertex.normal/np.linalg.norm(vertex.normal)
        n2 = normal/np.linalg.norm(normal)
        vertices[vi].normal = n1 + n2/np.linalg.norm(n1 + n2)
    face.append(vi)

# Recebe uma lista de índices de uma face (3+ vértices) e triangula (fan)
@staticmethod
def __triangulateFace(faceVertices):    
    if len(faceVertices) <= 3:
        return [faceVertices]
    v0 = faceVertices[0]
    triangles = []
    for i in range(2, len(faceVertices)):
        triangles.append([v0, faceVertices[i - 1], faceVertices[i]])
    return triangles

# Obtem o vertice da string v/t/n
@staticmethod
def __v(vertexAtrib):
    vertex = vertexAtrib.split("/")[0] 
    if(vertex):
        return int(vertex) - 1
    else:
        return -1

# Obtem a textura da string v/t/n  
@staticmethod
def __t(vertexAtrib):
    faceAtribs = vertexAtrib.split("/") 
    if(len(faceAtribs) > 1 and faceAtribs[1]):
        texture = faceAtribs[1]   
        return int(texture) - 1
    else:
        return -1

# Obtem a normal da string v/t/n
@staticmethod
def __n(vertexAtrib):
    faceAtribs = vertexAtrib.split("/") 
    if(len(faceAtribs) > 2 and faceAtribs[2]):
        normal = faceAtribs[2]
        return int(normal) - 1
    else:
        return -1