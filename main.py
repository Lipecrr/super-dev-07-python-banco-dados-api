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


@app.get("/pessoa/calcular-ano-nascimento")
def calcular_ano_nascimento(idade: int):
    ano_nascimento = 2025 - idade
    return {
        "ano_nascimento": ano_nascimento,
    }


@app.get("/pessoa/imc")
def calcular_imc(altura: float, peso: float):
    imc = peso / (altura * altura)

    if imc < 18.5:
        status = "Magreza"
        return {
        "peso": peso,
        "altura": altura,
        "imc": imc,
        "status": status,
    }
    elif imc >= 18.5 and imc <= 24.9:
        status = "Normal"
        return {
        "peso": peso,
        "altura": altura,
        "imc": imc,
        "status": status,
    }
    elif imc >= 25 and imc <= 29.9:
        status = "Sobrepeso"
        return {
        "peso": peso,
        "altura": altura,
        "imc": imc,
        "status": status,
    }
    elif imc >= 30 and imc <= 34.9:
        status = "Obesidade Grau I"
        return {
        "peso": peso,
        "altura": altura,
        "imc": imc,
        "status": status,
    }
    elif imc >= 40:
        status = "Obesidade Grau III (mórbida)"
        return {
        "peso": peso,
        "altura": altura,
        "imc": imc,
        "status": status,
    }