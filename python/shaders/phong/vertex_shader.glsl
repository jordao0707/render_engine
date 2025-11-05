#version 450
// Uniforms
layout(location = 1) uniform mat4 model;
layout(location = 2) uniform mat4 view;
layout(location = 3) uniform mat4 projection;

// layout(location = 7) uniform vec3 diffuseColor
// layout(location = 8) uniform vec3 specularColor;
// layout(location = 9) uniform vec3 ambientColor;


// Atributes
layout(location = 0) in vec3 aPos;
layout(location = 1) in vec3 aNormal;

// Outputs
out vec3 position;
out vec3 normal;

void main()
{   
    position = vec3(model * vec4(aPos, 1.0));
    normal = transpose(inverse(mat3(model))) * aNormal;
    gl_Position = projection * view * model * vec4(aPos, 1.0);
}