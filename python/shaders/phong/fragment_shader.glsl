#version 450
// Uniforms
layout(location = 4) uniform vec3 lightColor;
layout(location = 5) uniform vec3 lightPos;
layout(location = 6) uniform vec3 viewPos;

layout(location = 7) uniform vec3 diffuseColor;
layout(location = 8) uniform vec3 specularColor;
layout(location = 9) uniform vec3 ambientColor;

// Inputs
in vec3 position;
in vec3 normal;
// Outputs
out vec4 FragColor;   

void main()
{  
     // Ambient
    vec3 ambient = lightColor * ambientColor;

    // Diffuse
    vec3 norm = normalize(normal);
    vec3 lightDir = normalize(lightPos - position);
    float diff = max(dot(norm, lightDir), 0.0);
    vec3 diffuse = diff * diffuseColor;

    // Specular (Blinn-Phong)
    vec3 viewDir = normalize(viewPos - position);
    vec3 halfway = normalize(lightDir + viewDir);
    float spec = pow(max(dot(norm, halfway), 0.0),10);
    vec3 specular = spec * specularColor;

    vec3 result = ambient + diffuse + specular;
    FragColor = vec4(result, 1.0); 
    // vec3 i = normalize(lightPos - position);
    // vec3 v = normalize(viewPos - position);
    // vec3 n = normalize(normal);
    // vec3 r = reflect(-i, n);
    // vec3 ambient = ambientColor * lightColor;
    // float diff = max(dot(n, i), 0.0);
    // vec3 diffuse = diff * diffuseColor * lightColor;
    // float spec = pow(max(dot(r, v), 0.0), 32);
    // vec3 specular = spec * specularColor * lightColor;
    // vec3 pointColor = ambient + diffuse + specular;
    // FragColor = vec4(pointColor, 1.0);

    // // FragColor = vec4(normalize(i + v + diffuseColor + specularColor + ambientColor + lightColor), 1.0);
}