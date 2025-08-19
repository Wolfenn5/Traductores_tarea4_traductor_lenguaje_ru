a = 0;
b = 1;
contador = 0;

while contador < 10 {
    imprime a;
    siguiente = a + b;
    a = b;
    b = siguiente;
    contador = contador + 1;
}