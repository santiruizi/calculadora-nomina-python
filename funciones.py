"""
Santiago Ruiz Gallego
Codigo: 2460348
Fecha: 22 de octubre del 2024
"""

def calcularIncrementos(tipoE, salarioE):
    '''
    Proposito: Calcula el incremento salarial basado en el tipo de empleado.
    
    Parámetros:
    tipoE: tipo de dato entero
    salarioE: tipo de bdtao real
    
    Ejemplos de uso:
    >>> calcularIncrementos(1, 5000000)
    300000.0
    >>> calcularIncrementos(2, 5000000)
    450000.0
    
    Retorna:
    El incremento mensual, el cual es un dato de tipo real.
    '''
    if tipoE == 1:
        incremento = salarioE * 0.06
    else:
        incremento = salarioE * 0.09

    return incremento

def calcularSalarioNeto(salarioE, incrementos):
    '''
    Proposito: Calcula el salario neto después de aplicar los incrementos y deducciones.
    
    Parámetros:
    salarioE: dato de tipo real.
    incrementos: Dato de tipo real.

    Ejemplos de uso:
    >>> calcularSalarioNeto(5000000, 300000)
    4900000.0
    >>> calcularSalarioNeto(5000000, 450000)
    5050000.0
    
    Retorna:
    Salario neto, dato de tipo real.
    '''
    salarioN = salarioE + incrementos - (salarioE * 0.08)
    return salarioN
