import numpy as np

from vertex import *

class Mesh:
    def __init__(self, filePath, flat = False): 
        self.filePath = filePath
        if(filePath is not None):
            self.vertices, self.faces = self.read(filePath, flat)
         

    def getVertexNp(self, justNormal=False, justTexture=False, justColor=False, withColor=False):
        vertices = map(lambda v: v.to_array(justNormal,justTexture,justColor,withColor), self.vertices)
        return np.array(list(vertices), dtype=np.float32)
    
    def getFacesNp(self):
        return np.array(self.faces, dtype=np.uint32)

    def __repr__(self):
        return f"Object: {self.filePath}, Vertices: {self.vertices}"
    
    #  Ler arquivo .obj
    def read(self, filePath, flat = False):
        self.filePath = filePath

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
                    for triangleVertex in self.__triangulateFace(faceVertices):
                        face = []
                        for i, atrib in enumerate(triangleVertex):
                            v, n = self.__v(atrib), self.__n(atrib)
                            normal = normals[n] if n >= 0 else [0,0,0]
                            if(flat):
                                self.__normalForFace(v, vertices, normal, face)
                            else:
                                self.__normalForVertex(v, vertices, normal, face)
                        faces.append(face)
        return vertices, faces

    # Atribui normais ao vertices na logica do Flat Shading
    def __normalForFace(self, vi, vertices, normal, face):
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
    def __normalForVertex(self, vi, vertices, normal, face):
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
    def __triangulateFace(self, faceVertices):    
        if len(faceVertices) <= 3:
            return [faceVertices]
        v0 = faceVertices[0]
        triangles = []
        for i in range(2, len(faceVertices)):
            triangles.append([v0, faceVertices[i - 1], faceVertices[i]])
        return triangles

    # Obtem o vertice da string v/t/n
    def __v(self, vertexAtrib):
        vertex = vertexAtrib.split("/")[0] 
        if(vertex):
            return int(vertex) - 1
        else:
            return -1

    # Obtem a textura da string v/t/n  
    def __t(self, vertexAtrib):
        faceAtribs = vertexAtrib.split("/") 
        if(len(faceAtribs) > 1 and faceAtribs[1]):
            texture = faceAtribs[1]
            return int(texture) - 1
        else:
            return -1
   
    # Obtem a normal da string v/t/n
    def __n(self, vertexAtrib):
        faceAtribs = vertexAtrib.split("/") 
        if(len(faceAtribs) > 2 and faceAtribs[2]):
            normal = faceAtribs[2]
            return int(normal) - 1
        else:
            return -1