#include <unistd.h>
#include <stdlib.h>

int	main(int argc, char **argv)
{
	int	a;
	int	b;
	int	temp;

	if (argc == 3)
	{
		a = atoi(argv[1]);
		b = atoi(argv[2]);
		if (a < 0)
			a = -a;
		if (b < 0)
			b = -b;
		while (b != 0)
		{
			temp = b;
			b = a % b;
			a = temp;
		}
		if (a == 0)
			write(1, "0", 1);
		else
		{
			char c;

			if (a >= 10)
			{
				temp = a / 10;
				c = temp + '0';
				write(1, &c, 1);
			}
			c = a % 10 + '0';
			write(1, &c, 1);
		}
	}
	write(1, "\n", 1);
	return (0);
}
