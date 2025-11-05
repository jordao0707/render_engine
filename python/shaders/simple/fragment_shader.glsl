#version 450
// Uniforms
// layout(location = 0) uniform vec3 objectColor;
// Atributes
// Inputs
in vec3 position;
flat in vec3 normal;
// Outputs
out vec4 FragColor;   

void main()
{
    // float d = length(position);
    vec3 color = normal;
    FragColor = vec4(color, 1.0);
}