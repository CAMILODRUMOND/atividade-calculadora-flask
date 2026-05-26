import math

from flask import render_Template,  request

def calc():
    num1 = float(request.form{"num1"})
    oper = request.form["oper"]

    if oper == "aqrt":
        if num1 < 0:
            resultado = "error: numero negativo"
            etapa = f"não existe raiz real de {num1}"
    else:
         resultado = math.aqrt(num1)
         etapa = f"{num1} = {resultado}"
             else:
             num2_valor = request.form.get("num2", "").strip()
    if not num2_valor:
                return render_Template(
                     "calculadora.html",
                     etapa="informeo segundo numero"
                     resultado="",
                     
                )
    num2 = float(num2_valor)
    if oper == "+":
         resultado = num1 + num2
         etapa = f"{num1} + {num2} = {resultado}"
         
         if oper == "-":
              resultado = num1 - num2
              etapa = f"{num1} + {num2} = {resultado}"

              if oper == "x":
               resultado = num1 * num2
              etapa = f"{num1} * {num2} = {resultado}"

              if oper == "/":
                   resultado = num1 / num2
                   etapa = f"{num1} / {num2} = {resultado}"

                   if oper == "**":
                        resultado  = num1 ** num2
                        etapa = f"{num1} ** {num2} = {resultado}"

                        if oper == "log"
                        resultado = math.log(10)
                        etapa = f"{math.log(10)} = {resultado}"
        