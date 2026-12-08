#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i = 0;

	if (argc == 4 && argv[2][0] && !argv[2][1] && argv[3][0] && !argv[3][1])
	{ // verificamos se recebe 4 argumentos, e fazemos a verificação se o 2 e 3 são reais, alem de definir um limite de palavras.
		while (argv[1][i])
		{
			if (argv[1][i] == argv[2][0]) // ele verifica se é igual.
				argv[1][i] = argv[3][0]; // ele troca.
			write(1, &argv[1][i], 1); // escreve
			i++; // andamos
		}
	}
	write(1, "\n", 1);
	return (0);
}
