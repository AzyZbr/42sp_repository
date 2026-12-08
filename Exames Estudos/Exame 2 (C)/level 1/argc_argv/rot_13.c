#include <unistd.h>

int	main(int argc, char **argv)
{
	int		i = 0;
	char	c;

	if (argc == 2)
	{
		while (argv[1][i])
		{
			c = argv[1][i]; //atribuimos nosso arg no c
			if (c >= 'a' && c <= 'z')
				c = (c - 'a' + 13) % 26 + 'a'; //fazemos uma conta adicionando + 13
			else if (c >= 'A' && c <= 'Z') // e voltamos para o inicio com % 26
				c = (c - 'A' + 13) % 26 + 'A';
			write(1, &c, 1); // versão maiuscula.
			i++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
