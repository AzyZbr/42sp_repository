#include <unistd.h>

void print_bits(unsigned char octet)
{
	int i; // i

	i = 7; // valor a i de 7
	while (i >= 0) // se i for maior ou igual a 0
	{
		if ((octet >> i) & 1) //move os bits para a direita.
			write(1, "1", 1); //escreve o 1
		else
			write(1, "0", 1); // se não escreve o 0
		i--; // e volta uma casa.
	}
} // dicas começamos da direita para a esquerda por isso damos o valor de 7 ao i.
