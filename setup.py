from setuptools import setup, find_packages

setup(
    name="second_repo",                           # Nombre del paquete
    version="0.1.0",                                # Versión inicial
    packages=find_packages(),                       # Paquetes a incluir
    description="Un paquete pip simple de saludo",  # Breve descripción
    author="camilo colorado",                         # Tu nombre
    author_email="camilo.colorado@decathlon.com",                 # Tu correo electrónico
    url="https://github.com/camilo-deca/second_repo",     # URL del proyecto
)