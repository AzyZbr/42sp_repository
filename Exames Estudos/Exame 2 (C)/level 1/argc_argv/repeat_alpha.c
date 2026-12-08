#include <unistd.h>

int	main(int argc, char **argv)
{
	int		i = 0;
	int		n;
	char	c;

	if (argc == 2)
	{
		while (argv[1][i])
		{
			c = argv[1][i]; // damos a c o nosso argumento
			n = 1; // definimos um valor ao number.
			if (c >= 'a' && c <= 'z')
				n = c - 'a' + 1; // verificação e conta.
			else if (c >= 'A' && c <= 'Z')
				n = c - 'A' + 1; // versão maiuscula.
			while (n--) // encanto nosso n foi --
				write(1, &c, 1); // escrevemos
			i++; // e andamos uma casa no while principal.
		}
	}
	write(1, "\n", 1);
	return (0);
}
