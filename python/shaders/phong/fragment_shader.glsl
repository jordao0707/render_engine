#version 450

struct Material {
    vec3 ambient;
    vec3 diffuse;
    vec3 specular;
    float shininess;
};

struct Light {
    vec3 position;
    vec3 ambient;
    vec3 diffuse;
    vec3 specular;
};

uniform Light light; 
uniform Material material;   
uniform vec3 view_position;

// Inputs
in vec3 position;
in vec3 normal;

// Outputs
out vec4 FragColor;   

void main()
{  
    // vectors 
    vec3 normal_dir = normalize(normal);
    vec3 light_dir = normalize(light.position - position);
    vec3 view_dir = normalize(view_position - position);
    vec3 reflect_dir = reflect(-light_dir, normal_dir);

    
    // Ambient
    vec3 ambient = light.ambient * material.ambient;

    // Diffuse
    float diff = max(dot(normal_dir, light_dir), 0.0);
    vec3 diffuse = light.diffuse * diff * material.diffuse;

    // Specular 
    float spec = pow(max(dot(view_dir, reflect_dir), 0.0), material.shininess);
    vec3 specular = light.specular * spec * material.specular;
  

    FragColor = vec4(ambient + diffuse + specular, 1.0);
}