#include <unistd.h>

int	main(int argc, char **argv)
{
	int		i = 0;
	char	c;

	if (argc == 2)
	{
		while (argv[1][i])
		{
			c = argv[1][i]; // colocamos arg em c
			if (c >= 'a' && c <= 'z') // se for de a a z
				c -= 32; // diminuimos 32
			else if (c >= 'A' && c <= 'Z') 
				c += 32; // versão maiuscula + 32
			write(1, &c, 1); // escreve
			i++; // anda uma casa.
		}
	}
	write(1, "\n", 1);
	return (0);
}  //muda de minusculo pra maiusculo e maiusculo pra minusculo.
