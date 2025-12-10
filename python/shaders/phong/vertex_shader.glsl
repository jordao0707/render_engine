#version 450

// Uniforms
uniform mat4 model;
uniform mat4 view;
uniform mat4 projection;

// Atributes
layout(location = 0) in vec3 att_position;
layout(location = 1) in vec3 att_normal;

// Outputs
out vec3 position;
out vec3 normal;

void main()
{   
    position = vec3(model * vec4(att_position, 1.0));
    normal = transpose(inverse(mat3(model))) * att_normal;
    gl_Position = projection * view * model * vec4(att_position, 1.0);
}