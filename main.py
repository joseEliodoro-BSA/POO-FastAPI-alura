from fastapi import FastAPI, Query
import requests

# Comando para rodar o projeto
# uvicorn main:app --reload
app = FastAPI()

@app.get("/api/hello")
def hello_world():
    return {"Hello": "world"}

@app.get("/api/restaurante/")
def get_restaurante(restaurante: str = Query(None)):
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'
    response = requests.get(url)
    print(response)

    if response.status_code == 200:
        dados_json = response.json()
        if restaurante is None:
            return {"data": dados_json}

        dados_restaurante = {}
        for item in dados_json:
            if item["Company"] == restaurante:
                dados_restaurante.append({
                    "item": item['Item'],
                    "price": item['price'],
                    "description": item['description']
                })
        return {"restaurante": restaurante, "Cardapio": dados_restaurante}
    else: 
        print(f'O erro foi {response.status_code}')