import requests
from bs4 import BeautifulSoup

# URL de la página que quieres raspar
url = 'https://ejemplo.com'  # Cambia por la URL que necesites

# Hacer una solicitud GET a la página
response = requests.get(url)

# Verifica que la solicitud fue exitosa
if response.status_code == 200:
    print("Conexión exitosa a la página!")

    # Parsear el contenido HTML con BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')

    # Ejemplo: Extraer todos los títulos de una página (h1, h2, h3, etc.)
    titulos = soup.find_all(['h1', 'h2', 'h3'])
    for titulo in titulos:
        print(titulo.get_text())

    # Ejemplo: Extraer todos los enlaces (href) de la página
    enlaces = soup.find_all('a', href=True)
    for enlace in enlaces:
        print(enlace['href'])

else:
    print(f"Error {response.status_code}: No se pudo conectar a la página.")
