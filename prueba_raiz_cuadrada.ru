funcion raizCuadrada(n) {
    i = 0;
    while i * i <= n {
        i = i + 1;
    }
    return i - 1;
}

numero = 25;
resultado = raizCuadrada(numero);
imprime resultado;