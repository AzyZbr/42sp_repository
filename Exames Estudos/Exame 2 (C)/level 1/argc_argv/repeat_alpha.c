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
			c = argv[1][i];
			n = 1;
			if (c >= 'a' && c <= 'z')
				n = c - 'a' + 1;
			else if (c >= 'A' && c <= 'Z')
				n = c - 'A' + 1;
			while (n--)
				write(1, &c, 1);
			i++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
