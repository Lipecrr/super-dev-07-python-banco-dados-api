from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/greetings")

def saudacoes():
    return {"mensagem": "Hello World"}


@app.get("/calculadora")
def calculadora(numero1: int, numero2: int):
    soma = numero1 + numero2
    return {"resultado": soma}

# (query) vao depois da ? ex.: /caluladora/expert?operacao=soma&n1=100&n2=200
@app.get("/calculadora/expert")
def calculadora_expert(operacao: str, n1: int, n2: int):
    if operacao not in ["somar", "subtrair", "multiplicar", "dividir"]:
        return HTTPException(
            status_code=400,
            detail="Operação inválida. Opções disponíveis [somar/subtrair/multiplicar/dividir]"
        )
    
    if operacao == "somar":
        resultado = n1 + n2
        return{
            "n1": n1,
            "n2": n2,
            "operacao": operacao,
            "resultado": resultado,
        }
    elif operacao == "subtrair":
        resultado = n1 - n2
        return{
            "n1": n1,
            "n2": n2,
            "operacao": operacao,
            "resultado": resultado,
        }
    elif operacao == "multiplicar":
        resultado = n1 * n2
        return{
            "n1": n1,
            "n2": n2,
            "operacao": operacao,
            "resultado": resultado,
        }
    elif operacao == "dividir":
        resultado = n1 / n2
        return{
            "n1": n1,
            "n2": n2,
            "operacao": operacao,
            "resultado": resultado,
        }


@app.get("/pessoa/nome-completo")
def concatenar_nome(nome: str, sobrenome: str):
    nome_completo = nome + " " + sobrenome
    return {
        "nomeCompleto": nome_completo,
    }

